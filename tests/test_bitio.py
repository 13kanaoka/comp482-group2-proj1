import random
import unittest

from huffman.bitio import BitReader, BitWriter


class BitIOTest(unittest.TestCase):
    def test_nothing_written(self):
        self.assertEqual(BitWriter().flush(), b"")

    def test_last_byte_is_padded(self):
        writer = BitWriter()
        writer.write(0b101, 3)
        self.assertEqual(writer.flush(), bytes([0b10100000]))

    def test_code_spans_two_bytes(self):
        writer = BitWriter()
        writer.write(0b111111, 6)
        writer.write(0b0001, 4)
        self.assertEqual(writer.flush(), bytes([0b11111100, 0b01000000]))

    def test_leading_zeros_are_kept(self):
        writer = BitWriter()
        writer.write(0, 7)
        writer.write(1, 1)
        self.assertEqual(writer.flush(), bytes([1]))

    def test_flush_twice_gives_the_same_bytes(self):
        writer = BitWriter()
        writer.write(0b11, 2)
        self.assertEqual(writer.flush(), writer.flush())

    def test_read_past_end(self):
        reader = BitReader(b"\x80")
        self.assertEqual([reader.read_bit() for _ in range(8)], [1, 0, 0, 0, 0, 0, 0, 0])
        with self.assertRaises(EOFError):
            reader.read_bit()

    def test_roundtrip_with_long_codes(self):
        rng = random.Random(482)
        writer = BitWriter()
        expected = ""
        for _ in range(1000):
            length = rng.randint(1, 255)
            code = rng.getrandbits(length)
            writer.write(code, length)
            expected += format(code, f"0{length}b")

        reader = BitReader(writer.flush())
        actual = "".join(str(reader.read_bit()) for _ in expected)
        self.assertEqual(actual, expected)


if __name__ == "__main__":
    unittest.main()