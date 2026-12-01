# C-QUAM self test: feeds stereo test audio (2 x 8 bit, 44.1 kHz) into cohi_stemlab_live_upconverter,
# demodulates the I/Q output (envelope + phase) and prints pilot level and channel separation.
# Usage: python3 tools/cquam_selftest.py ./sources/cohi_stemlab_live_upconverter left|right|mono|wide|silence
# Needs numpy and scipy.
import socket, subprocess, sys, time, threading
import numpy as np
from scipy import signal

BIN = sys.argv[1]   # path to cohi_stemlab_live_upconverter
CASE = sys.argv[2]
FS_IQ = 250000
OFFSET = 20000.0         # Traeger bei LO+20 kHz
LO = 1000000
SECS = 7.0
AR = int(sys.argv[3]) if len(sys.argv) > 3 else 88200

def make_audio(case, n):
    t = np.arange(n) / AR
    if case == "left":
        l = 0.6*np.sin(2*np.pi*1000*t); r = 0*t
    elif case == "right":
        l = 0*t; r = 0.6*np.sin(2*np.pi*1000*t)
    elif case == "mono":
        l = 0.6*np.sin(2*np.pi*1000*t); r = l.copy()
    elif case == "wide":   # L 9 kHz, R 7 kHz  -> 10 kHz Bandbreite
        l = 0.5*np.sin(2*np.pi*9000*t); r = 0.5*np.sin(2*np.pi*7000*t)
    elif case == "silence":
        l = 0*t; r = 0*t
    return l, r

def sender(stop):
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    n_total = int(AR*(SECS+2))
    l, r = make_audio(CASE, n_total)
    q = lambda x: np.clip(np.round(x*127)+128, 0, 255).astype(np.uint8)
    inter = np.empty(2*n_total, dtype=np.uint8)
    inter[0::2] = q(l); inter[1::2] = q(r)
    chunk = 735  # 1/60 s  (1470 Byte, wie ffmpeg-udp-Pakete grob)
    t0 = time.monotonic()
    k = 0
    while not stop.is_set() and k*chunk < n_total:
        s.sendto(inter[2*k*chunk:2*(k+1)*chunk].tobytes(), ("127.0.0.1", 17000))
        k += 1
        d = t0 + k*chunk/AR - time.monotonic()
        if d > 0: time.sleep(d)

stop = threading.Event()
cmd = [BIN, "--lo-freq", str(LO), "--iq-sample-rate", str(FS_IQ),
       "--live-channel", f"17000:{LO+int(OFFSET)}:{AR}:cquam", "--modulation-depth", "0.8"]
p = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
time.sleep(0.3)
th = threading.Thread(target=sender, args=(stop,)); th.start()
need = int(FS_IQ*SECS)*8
buf = b""
while len(buf) < need:
    buf += p.stdout.read(65536)
stop.set(); p.kill(); th.join()
iq = np.frombuffer(buf[:need], dtype=np.float32).reshape(-1, 2)
z = iq[:,0] + 1j*iq[:,1]
z = z[int(FS_IQ*3):]                      # erste 3 s: AGC-Einschwingen
n = np.arange(len(z))
z = z * np.exp(-2j*np.pi*OFFSET*n/FS_IQ)
z = z * np.exp(-1j*np.angle(np.mean(z)))      # Traegerphase (PLL-Ersatz)
# Tiefpass 12 kHz, Dezimation 5 -> 50 kS/s
sos = signal.butter(8, 12000, fs=FS_IQ, output="sos")
zf = signal.sosfiltfilt(sos, z)[::5]
fs = FS_IQ/5
A = np.abs(zf); phi = np.angle(zf)
B = A*np.tan(phi)
# Pilot: <100 Hz in B
sos_p = signal.butter(4, 60, fs=fs, output="sos")
Bp = signal.sosfiltfilt(sos_p, B)
Bs = B - Bp
Mm = A - np.mean(A)
Mm = Mm - signal.sosfiltfilt(sos_p, Mm)
# Pilot-Amplitude: 25 Hz Korrelation
tt = np.arange(len(Bp))/fs
c = np.exp(-2j*np.pi*25*tt)
pil = 2*abs(np.mean(Bp*c))
# Huellkurven-Mittel / Trägerlage
Lc = Mm + Bs; Rc = Mm - Bs
def tone_amp(x, f):
    c = np.exp(-2j*np.pi*f*np.arange(len(x))/fs)
    return 2*abs(np.mean(x*c))
freqs = {"left":[1000], "right":[1000], "mono":[1000], "wide":[9000,7000], "silence":[1000]}[CASE]
print(f"CASE {CASE}: mean|z|={np.mean(A):.4f}  min|z|={A.min():.3f} max|z|={A.max():.3f}")
print(f"  pilot 25 Hz amplitude (in B, carrier=1): {pil:.4f}  (Soll 0.05)")
for f in freqs:
    print(f"  {f} Hz:  L={tone_amp(Lc,f):.4f}  R={tone_amp(Rc,f):.4f}  -> L/R-Verhaeltnis {20*np.log10((tone_amp(Lc,f)+1e-9)/(tone_amp(Rc,f)+1e-9)):+.1f} dB")
