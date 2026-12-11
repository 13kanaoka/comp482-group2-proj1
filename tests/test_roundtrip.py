import random
import unittest
from pathlib import Path

from huffman.codec import compress, decompress
from huffman.container import HEADER_SIZE

DATASETS = Path(__file__).resolve().parent.parent / "datasets"


class RoundtripTest(unittest.TestCase):
    def assert_roundtrip(self, data):
        self.assertEqual(decompress(compress(data)), data)

    def test_empty(self):
        self.assert_roundtrip(b"")
        self.assertEqual(len(compress(b"")), HEADER_SIZE)

    def test_single_distinct_byte(self):
        self.assert_roundtrip(b"a")
        self.assert_roundtrip(b"a" * 1000)

    def test_abracadabra(self):
        data = b"abracadabra"
        self.assert_roundtrip(data)
        # 23 bits of codes fit in 3 bytes
        self.assertEqual(len(compress(data)), HEADER_SIZE + 3)

    def test_all_byte_values(self):
        self.assert_roundtrip(bytes(range(256)) * 3)

    def test_random_bytes(self):
        self.assert_roundtrip(random.Random(482).randbytes(100_000))

    def test_datasets(self):
        files = [path for path in DATASETS.iterdir() if path.suffix in {".txt", ".py"}]
        self.assertTrue(files)
        for path in files:
            with self.subTest(path.name):
                self.assert_roundtrip(path.read_bytes())

    def test_cut_off_file_is_rejected(self):
        with self.assertRaises(ValueError):
            decompress(compress(b"abracadabra")[:-1])

    def test_unknown_code_is_rejected(self):
        # one symbol only uses code 0, so a 1 bit is invalid
        blob = compress(b"a")[:HEADER_SIZE] + b"\x80"
        with self.assertRaises(ValueError):
            decompress(blob)


if __name__ == "__main__":
    unittest.main()