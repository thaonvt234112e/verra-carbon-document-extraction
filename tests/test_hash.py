import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "04_MaNguon"))
from verify_sha256 import check

class HashTest(unittest.TestCase):
    def test_integrity(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            expected = "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad"
            self.assertEqual(check(root, "sample", expected), "MISSING")
            (root / "sample").write_bytes(b"abc")
            self.assertEqual(check(root, "sample", expected), "MATCH")
            (root / "sample").write_bytes(b"abd")
            self.assertEqual(check(root, "sample", expected), "MISMATCH")
            self.assertEqual(check(root, "../sample", expected), "INVALID_PATH")
