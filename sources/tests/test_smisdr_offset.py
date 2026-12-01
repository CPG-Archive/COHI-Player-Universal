####################################################
# COHI-Player-Universal
# Tests of smisdr_offset (offset binary) for all DAC widths
# V1.2.6, 30.11.2026, RL81
####################################################

"""
Tests of the offset binary option (smisdr_offset) of hwconfig: smisdr for every DAC width.

    cd sources && python3 -m unittest discover -s tests -t . -v

No hardware, no PyQt5 and no psutil are needed (small stand-ins are installed if they are missing).
The end-to-end tests build the real cohi_native_upconverter with g++ (skipped without a compiler),
run SmisdrBackend.configure_track() against a fake smiSDR on localhost and check what arrives at
the data port.
"""
import os
import shutil
import socket
import subprocess
import sys
import tempfile
import threading
import time
import types
import unittest

import numpy as np

SOURCES = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if SOURCES not in sys.path:
    sys.path.insert(0, SOURCES)


def _install_stand_ins():
    try:
        import PyQt5.QtCore  # noqa: F401
    except ImportError:
        class _Bound:
            def __init__(self): self._slots = []
            def connect(self, slot): self._slots.append(slot)
            def disconnect(self, slot=None): self._slots.clear()
            def emit(self, *args):
                for slot in list(self._slots):
                    slot(*args)

        class pyqtSignal:
            def __init__(self, *types): self._name = None
            def __set_name__(self, owner, name): self._name = "_sig_" + name
            def __get__(self, obj, objtype=None):
                if obj is None:
                    return self
                return obj.__dict__.setdefault(self._name, _Bound())

        class QObject:
            def __init__(self, *args, **kwargs): pass

        class _Any:
            def __init__(self, *args, **kwargs): pass
            def __getattr__(self, name): return _Any()
            def __call__(self, *args, **kwargs): return _Any()

        core = types.ModuleType("PyQt5.QtCore")
        core.QObject, core.pyqtSignal = QObject, pyqtSignal
        core.__getattr__ = lambda name: _Any
        pkg = types.ModuleType("PyQt5")
        pkg.QtCore = core
        sys.modules["PyQt5"], sys.modules["PyQt5.QtCore"] = pkg, core
    try:
        import psutil  # noqa: F401
    except ImportError:
        ps = types.ModuleType("psutil")
        ps.Error = type("Error", (Exception,), {})
        ps.NoSuchProcess = type("NoSuchProcess", (ps.Error,), {})
        ps.AccessDenied = type("AccessDenied", (ps.Error,), {})
        ps.process_iter = lambda attrs=None: []
        ps.Process = lambda pid=None: types.SimpleNamespace(nice=lambda *a: None, ionice=lambda *a: None)
        ps.__getattr__ = lambda name: 0
        sys.modules["psutil"] = ps


_install_stand_ins()
import smisdr_backend as sb                                              # noqa: E402

RATE = 250_000
CENTERS = {8: 128, 816: 128, 10: 512, 12: 2048, 14: 8192}


class FakeDevice:
    """smiSDR on localhost: a control port (commands recorded) and a data port (bytes recorded)"""

    def __init__(self):
        self.commands, self.connections = [], []
        self._stop = False
        self._lock = threading.Lock()
        self.data_srv, self.ctrl_srv = self._listen(), self._listen()
        self.data_port = self.data_srv.getsockname()[1]
        self.control_port = self.ctrl_srv.getsockname()[1]
        threading.Thread(target=self._ctrl_loop, daemon=True).start()
        threading.Thread(target=self._data_loop, daemon=True).start()

    @staticmethod
    def _listen():
        srv = socket.socket()
        srv.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        srv.bind(("127.0.0.1", 0))
        srv.listen(8)
        srv.settimeout(0.2)
        return srv

    def _ctrl_loop(self):
        while not self._stop:
            try:
                conn, _ = self.ctrl_srv.accept()
            except socket.timeout:
                continue
            except OSError:
                return
            with conn:
                conn.settimeout(1.0)
                try:
                    text = conn.recv(256).decode("ascii", "replace")
                except OSError:
                    text = ""
            with self._lock:
                self.commands.append(text)

    def _data_loop(self):
        while not self._stop:
            try:
                conn, _ = self.data_srv.accept()
            except socket.timeout:
                continue
            except OSError:
                return
            buf = bytearray()
            with self._lock:
                self.connections.append(buf)
            threading.Thread(target=self._reader, args=(conn, buf), daemon=True).start()

    def _reader(self, conn, buf):
        conn.settimeout(0.5)
        with conn:
            while not self._stop:
                try:
                    chunk = conn.recv(1 << 16)
                except socket.timeout:
                    continue
                except OSError:
                    return
                if not chunk:
                    return
                with self._lock:
                    buf.extend(chunk)

    def data(self):
        with self._lock:
            return bytes(self.connections[0]) if self.connections else b""

    def close(self):
        self._stop = True
        for srv in (self.data_srv, self.ctrl_srv):
            srv.close()


# ======================================================================================
class ConvertTest(unittest.TestCase):
    def test_centers(self):
        for fmt, center in CENTERS.items():
            self.assertEqual(sb.smisdr_offset_center(fmt), center, fmt)

    def test_offset_binary_for_every_dac_width(self):
        for fmt, center in CENTERS.items():
            limit = center - 1
            if fmt in sb.SMISDR_FORMATS_WIDE:
                raw = np.array([-limit, -1, 0, 1, limit], dtype="<i2").tobytes()
            else:
                raw = np.array([-127, -1, 0, 1, 127], dtype=np.int8).tobytes()
            out = sb.convert_rf_block(raw, fmt, True)
            dtype = np.uint8 if fmt == sb.SMISDR_FORMAT_8 else "<u2"
            values = np.frombuffer(out, dtype=dtype).astype(int)
            lim = limit if fmt in sb.SMISDR_FORMATS_WIDE else 127
            self.assertEqual(list(values), [center - lim, center - 1, center, center + 1, center + lim], fmt)
            self.assertGreaterEqual(int(values.min()), 1)
            self.assertLessEqual(int(values.max()), 2 * center - 1)

    def test_without_offset_only_8_in_16_is_converted(self):
        raw8 = np.array([-5, 0, 5], dtype=np.int8).tobytes()
        self.assertEqual(sb.convert_rf_block(raw8, sb.SMISDR_FORMAT_8, False), raw8)
        self.assertEqual(list(np.frombuffer(sb.convert_rf_block(raw8, sb.SMISDR_FORMAT_8_IN_16, False),
                                            dtype="<i2")), [-5, 0, 5])
        raw12 = np.array([-5, 0, 5], dtype="<i2").tobytes()
        self.assertEqual(sb.convert_rf_block(raw12, 12, False), raw12)
        self.assertFalse(sb.rf_needs_conversion(12, False))
        self.assertTrue(sb.rf_needs_conversion(12, True))
        self.assertTrue(sb.rf_needs_conversion(sb.SMISDR_FORMAT_8_IN_16, False))
        with self.assertRaises(ValueError):
            sb.convert_rf_block(b"\x00\x00\x00", 12, True)               # a split sample

    def test_offset_is_kept_for_every_format(self):
        for fmt in sb.SMISDR_FORMATS:
            backend = sb.SmisdrBackend(sample_format=fmt, offset_binary=True)
            self.assertTrue(backend.offset_binary, fmt)                   # was: only for format 8
            self.assertIn("unsigned", backend._format_label(), fmt)
            self.assertFalse(sb.SmisdrBackend(sample_format=fmt, offset_binary=False).offset_binary)


class PumpAlignmentTest(unittest.TestCase):
    """a 16 bit sample can be split between two reads of the pipe"""

    def run_pump(self, fmt, offset, pieces):
        rfd, wfd = os.pipe()
        sent = bytearray()
        sock = types.SimpleNamespace(sendall=lambda data: sent.extend(data))
        backend = sb.SmisdrBackend(sample_format=fmt, offset_binary=offset)
        proc = types.SimpleNamespace(stdout=os.fdopen(rfd, "rb", buffering=0), poll=lambda: 0,
                                     terminate=lambda: None)
        stop = threading.Event()
        thread = threading.Thread(target=backend._pump_loop, args=(proc, sock, stop))
        thread.start()
        for piece in pieces:
            os.write(wfd, piece)
            time.sleep(0.02)
        os.close(wfd)
        thread.join(5)
        proc.stdout.close()
        return bytes(sent)

    def test_odd_pieces_equal_one_block(self):
        rng = np.random.default_rng(7)
        for fmt, limit in ((10, 511), (12, 2047), (14, 8191)):
            raw = rng.integers(-limit, limit + 1, 301).astype("<i2").tobytes()
            cuts, pieces, pos = [1, 4, 3, 100, 7, 1, len(raw) - 116], [], 0
            for n in cuts:
                pieces.append(raw[pos:pos + n])
                pos += n
            self.assertEqual(self.run_pump(fmt, True, pieces), sb.convert_rf_block(raw, fmt, True), fmt)
            self.assertEqual(self.run_pump(fmt, False, pieces), raw, fmt)

    def test_8_bit_formats(self):
        raw = np.arange(-100, 100, dtype=np.int8).tobytes()
        pieces = [raw[:7], raw[7:8], raw[8:150], raw[150:]]
        for fmt, offset in ((sb.SMISDR_FORMAT_8, True), (sb.SMISDR_FORMAT_8_IN_16, False),
                            (sb.SMISDR_FORMAT_8_IN_16, True), (sb.SMISDR_FORMAT_8, False)):
            self.assertEqual(self.run_pump(fmt, offset, pieces),
                             sb.convert_rf_block(raw, fmt, offset), (fmt, offset))


# ======================================================================================
def build_upconverter(directory):
    src = os.path.join(SOURCES, "cohi_native_upconverter.cpp")
    exe = os.path.join(directory, "cohi_native_upconverter")
    compiler = shutil.which("g++") or shutil.which("c++")
    if compiler is None or not os.path.isfile(src):
        return None
    done = subprocess.run([compiler, "-O2", "-o", exe, src, "-lm", "-lpthread"], capture_output=True)
    return exe if done.returncode == 0 else None


class EndToEndTest(unittest.TestCase):
    """real upconverter, real pump, fake smiSDR"""

    @classmethod
    def setUpClass(cls):
        cls.dir = tempfile.mkdtemp(prefix="player_up_")
        cls.exe = build_upconverter(cls.dir)

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.dir, True)

    def setUp(self):
        if self.exe is None:
            self.skipTest("no C++ compiler")

    def play(self, fmt, offset, frames=50_000, center=1_000_000, offset_hz=10_000, amplitude=0.4):
        device = FakeDevice()
        self.addCleanup(device.close)
        backend = sb.SmisdrBackend(address="127.0.0.1", data_port=device.data_port,
                                   control_port=device.control_port, rate_setting=5_000_000,
                                   sample_format=fmt, offset_binary=offset,
                                   upconverter_tool_path=self.exe)
        errors = []
        backend.errorOccurred.connect(errors.append)
        self.assertTrue(backend.configure_track(RATE, center), errors)
        t = np.arange(frames) / RATE
        z = amplitude * np.exp(2j * np.pi * offset_hz * t)
        iq = np.empty(2 * frames, dtype="<i2")
        iq[0::2], iq[1::2] = np.rint(z.real * 32767), np.rint(z.imag * 32767)
        backend.data_sock.send(iq.tobytes())
        process = backend._upconverter_process
        process.stdin.close()                                     # end of the track: the tool drains
        backend._pump_thread.join(15)
        self.assertFalse(backend._pump_thread.is_alive())
        backend._stop_processes()
        time.sleep(0.2)
        self.assertEqual(errors, [], errors)
        return device, device.data()

    def as_values(self, fmt, data):
        if fmt == sb.SMISDR_FORMAT_8:
            return np.frombuffer(data, dtype=np.int8).astype(np.int64)
        return np.frombuffer(data[: len(data) // 2 * 2], dtype="<i2").astype(np.int64)

    def test_commands(self):
        device, _ = self.play(12, True, frames=5_000)
        # the player asks the operating mode first ("mode", see smisdr_modes.py); a plain smiSDR
        # does not answer, so width and rate follow as before
        self.assertEqual(device.commands, ["mode\n", "width 16\n", "rate 5.0\n"])

    def test_unsigned_equals_signed_plus_center_for_every_format(self):
        """same input, same deterministic upconverter: the offset run is the signed run + 2^(bits-1)"""
        for fmt, center in CENTERS.items():
            with self.subTest(fmt=fmt):
                _, signed_bytes = self.play(fmt, False)
                _, offset_bytes = self.play(fmt, True)
                signed = self.as_values(fmt, signed_bytes)
                if fmt == sb.SMISDR_FORMAT_8:
                    unsigned = np.frombuffer(offset_bytes, dtype=np.uint8).astype(np.int64)
                elif fmt == sb.SMISDR_FORMAT_8_IN_16:
                    unsigned = np.frombuffer(offset_bytes[: len(offset_bytes) // 2 * 2], dtype="<i2").astype(np.int64)
                else:
                    unsigned = np.frombuffer(offset_bytes[: len(offset_bytes) // 2 * 2], dtype="<u2").astype(np.int64)
                n = min(len(signed), len(unsigned))
                self.assertGreater(n, 800_000)
                np.testing.assert_array_equal(unsigned[:n] - center, signed[:n], err_msg=str(fmt))
                self.assertGreaterEqual(int(unsigned.min()), 0)
                self.assertLessEqual(int(unsigned.max()), 2 * center - 1)
                self.assertGreater(int(unsigned.max() - center), center // 8)      # the signal is there
                self.assertAlmostEqual(float(np.mean(unsigned[: n // 2])) / center, 1.0, delta=0.03)

    def test_carrier_frequency_is_unchanged_by_the_offset(self):
        for fmt in (10, 12, 14, sb.SMISDR_FORMAT_8_IN_16):
            _, data = self.play(fmt, True)
            x = self.as_values(fmt, data) if fmt == sb.SMISDR_FORMAT_8_IN_16 else \
                np.frombuffer(data[: len(data) // 2 * 2], dtype="<u2").astype(np.float64)
            seg = x[len(x) // 3: len(x) // 3 + (1 << 18)].astype(np.float64)
            mag = np.abs(np.fft.rfft((seg - seg.mean()) * np.hanning(len(seg))))
            freq = np.fft.rfftfreq(len(seg), 1 / 5_000_000)
            self.assertAlmostEqual(float(freq[np.argmax(mag)]), 1_010_000, delta=800, msg=str(fmt))


if __name__ == "__main__":
    unittest.main(verbosity=2)
