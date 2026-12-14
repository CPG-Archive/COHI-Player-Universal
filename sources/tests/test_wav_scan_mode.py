####################################################
# COHI-Player-Universal
# Tests of wav_scan_mode (suffix / chain): recognition of chained WAV files
# 02.12.2026, CPG
####################################################

"""
Tests of the WAV file recognition (config_sdr.yaml: wav_scan_mode).

    cd sources && python3 -m unittest discover -s tests -t . -v

Real auxi WAV files with a complete 216 byte header are written to a temporary
directory; no hardware and no PyQt5 are needed.
"""
import os
import shutil
import struct
import sys
import tempfile
import threading
import unittest

SOURCES = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if SOURCES not in sys.path:
    sys.path.insert(0, SOURCES)

import player_config  # noqa: E402
from player_config import PlayerConfig, natural_key  # noqa: E402


def write_auxi_wav(path, next_name="", data_bytes=400):
    """auxi WAV file as written by SDRuno (16 bit stereo I/Q, 216 byte header)"""
    systemtime = struct.pack("<8H", 2026, 12, 2, 2, 20, 15, 0, 0)
    auxi = (systemtime + systemtime
            + struct.pack("<5I", 1_000_000, 0, 0, 0, 0)      # centerfreq, AD, IF, BW, IQOffset
            + b"\x00" * 16
            + next_name.encode("utf-8").ljust(96, b"\x00"))
    fmt = struct.pack("<HHIIHH", 1, 2, 250_000, 1_000_000, 4, 16)
    body = (b"WAVE" + b"fmt " + struct.pack("<I", 16) + fmt
            + b"auxi" + struct.pack("<I", len(auxi)) + auxi
            + b"data" + struct.pack("<I", data_bytes))
    with open(path, "wb") as fh:
        fh.write(b"RIFF" + struct.pack("<I", len(body) + data_bytes) + body)
        fh.write(b"\x00" * data_bytes)
    assert os.path.getsize(path) == 216 + data_bytes


class WavScanModeTest(unittest.TestCase):
    def setUp(self):
        self.root = tempfile.mkdtemp(prefix="cohi_wavscan_")
        a = os.path.join(self.root, "A")
        sub = os.path.join(a, "sub")
        c = os.path.join(self.root, "C")
        for d in (a, sub, c):
            os.makedirs(d)
        w = lambda d, name, nxt="": write_auxi_wav(os.path.join(d, name), nxt)  # noqa: E731
        # directory A: all special cases of wav_scan_mode: chain
        w(a, "single.wav")
        w(a, "chainX_start.wav", "chainX_b.wav")
        w(a, "chainX_b.wav", "chainX_c.wav")
        w(a, "chainX_c.wav")
        w(a, "r_10.wav", "r_2.wav")                      # ring r_10 -> r_2 -> r_5 -> r_10
        w(a, "r_2.wav", "r_5.wav")
        w(a, "r_5.wav", "r_10.wav")
        w(a, "p_a.wav", "p_b.wav")                       # chain ending in a ring
        w(a, "p_b.wav", "p_c.wav")
        w(a, "p_c.wav", "p_b.wav")
        w(a, "m.wav", "gone.wav")                        # follow-up file missing
        w(a, "x1.wav", "shared.wav")                     # two files with the same follow-up file
        w(a, "x2.wav", "shared.wav")
        w(a, "shared.wav")
        w(a, "UP.WAV", "UP2.wav")                        # upper case, spelling differs
        w(a, "up2.WAV")
        w(a, "w1.wav", "C:\\SDR\\recordings\\w2.wav")    # path written by Windows software
        w(a, "w2.wav")
        with open(os.path.join(a, "invalid.wav"), "wb") as fh:
            fh.write(b"not a wav file")
        # subdirectory: classic _0 chain and a single file
        w(sub, "s_0.wav", "s_1.wav")
        w(sub, "s_1.wav")
        w(sub, "loner.wav")
        # directory C: ring of _0 files (made the old code loop endlessly)
        w(c, "q_0.wav", "q_1.wav")
        w(c, "q_1.wav", "q_0.wav")
        self.a, self.sub, self.c = a, sub, c

    def tearDown(self):
        shutil.rmtree(self.root, ignore_errors=True)

    def scan(self, mode, *dirs):
        config = PlayerConfig()
        config.media_paths = list(dirs)
        config.wav_scan_mode = mode
        config.scan_tracks()
        return {os.path.relpath(t[0].file_path, self.root):
                [os.path.basename(s.file_path) for s in t] for t in config.tracks}

    def test_chain_mode(self):
        tracks = self.scan("chain", self.a)
        expected = {
            "A/single.wav": ["single.wav"],
            "A/chainX_start.wav": ["chainX_start.wav", "chainX_b.wav", "chainX_c.wav"],
            "A/r_2.wav": ["r_2.wav", "r_5.wav", "r_10.wav"],
            "A/p_a.wav": ["p_a.wav", "p_b.wav", "p_c.wav"],
            "A/m.wav": ["m.wav"],
            "A/x1.wav": ["x1.wav", "shared.wav"],
            "A/x2.wav": ["x2.wav", "shared.wav"],
            "A/UP.WAV": ["UP.WAV", "up2.WAV"],
            "A/w1.wav": ["w1.wav", "w2.wav"],
            "A/sub/s_0.wav": ["s_0.wav", "s_1.wav"],
            "A/sub/loner.wav": ["loner.wav"],
        }
        self.assertEqual(tracks, expected)

    def test_chain_mode_hides_chain_parts(self):
        listed = set(self.scan("chain", self.a))
        for part in ("chainX_b.wav", "chainX_c.wav", "r_5.wav", "r_10.wav", "p_b.wav",
                     "shared.wav", "up2.WAV", "w2.wav", "invalid.wav"):
            self.assertNotIn("A/" + part, listed)
        self.assertNotIn("A/sub/s_1.wav", listed)

    def test_suffix_mode_unchanged(self):
        tracks = self.scan("suffix", self.a)
        self.assertEqual(tracks, {"A/sub/s_0.wav": ["s_0.wav", "s_1.wav"]})

    def test_ring_does_not_hang(self):
        result = {}
        worker = threading.Thread(target=lambda: result.update(
            suffix=self.scan("suffix", self.c), chain=self.scan("chain", self.c)), daemon=True)
        worker.start()
        worker.join(timeout=10)
        self.assertFalse(worker.is_alive(), "scan_tracks() hangs in a ring of chained files")
        self.assertEqual(result["suffix"], {"C/q_0.wav": ["q_0.wav", "q_1.wav"]})
        self.assertEqual(result["chain"], {"C/q_0.wav": ["q_0.wav", "q_1.wav"]})

    def test_segment_byte_positions(self):
        config = PlayerConfig()
        config.media_paths = [self.a]
        config.wav_scan_mode = "chain"
        config.scan_tracks()
        track = next(t for t in config.tracks if t[0].file_path.endswith("chainX_start.wav"))
        self.assertEqual([(s.start_byte, s.stop_byte) for s in track],
                         [(0, 400), (401, 801), (802, 1202)])

    def test_natural_sort(self):
        names = ["r_10.wav", "r_2.wav", "R_5.wav", "r_1.wav"]
        self.assertEqual(sorted(names, key=natural_key),
                         ["r_1.wav", "r_2.wav", "R_5.wav", "r_10.wav"])

    def test_config_value(self):
        self.assertEqual(PlayerConfig().wav_scan_mode, "suffix")          # default
        self.assertEqual(player_config.parse_wav_scan_mode(None), "suffix")   # key missing
        self.assertEqual(player_config.parse_wav_scan_mode(""), "suffix")
        self.assertEqual(player_config.parse_wav_scan_mode(" Chain "), "chain")
        self.assertEqual(player_config.parse_wav_scan_mode("suffix"), "suffix")
        with self.assertRaises(ValueError):
            player_config.parse_wav_scan_mode("everything")


if __name__ == "__main__":
    unittest.main()
