import io
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path

from huffman.__main__ import main


class CliTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.folder = Path(folder.name)

    def run_cli(self, command, source, target):
        # keep the messages out of the test output
        with redirect_stdout(io.StringIO()), redirect_stderr(io.StringIO()):
            return main([command, str(source), str(target)])

    def test_roundtrip(self):
        original = self.folder / "original.txt"
        packed = self.folder / "packed.huf"
        restored = self.folder / "restored.txt"
        original.write_bytes(b"abracadabra")

        self.assertEqual(self.run_cli("compress", original, packed), 0)
        self.assertEqual(self.run_cli("decompress", packed, restored), 0)
        self.assertEqual(restored.read_bytes(), original.read_bytes())

    def test_missing_input(self):
        target = self.folder / "out.huf"
        self.assertEqual(self.run_cli("compress", self.folder / "nope", target), 1)
        self.assertFalse(target.exists())

    def test_bad_file_leaves_no_output(self):
        source = self.folder / "junk.huf"
        target = self.folder / "out.txt"
        source.write_bytes(b"not a huffman file")

        self.assertEqual(self.run_cli("decompress", source, target), 1)
        self.assertFalse(target.exists())


if __name__ == "__main__":
    unittest.main()