import unittest

from huffman.container import HEADER_SIZE, read_header, write_header


class ContainerTest(unittest.TestCase):
    def test_header_size_is_fixed(self):
        self.assertEqual(HEADER_SIZE, 264)
        self.assertEqual(len(write_header(0, {})), 264)
        self.assertEqual(len(write_header(11, {97: 1, 98: 1})), 264)

    def test_layout(self):
        header = write_header(258, {0: 1, 255: 1})
        self.assertEqual(header[:8], bytes([0, 0, 0, 0, 0, 0, 1, 2]))
        self.assertEqual(header[8], 1)
        self.assertEqual(header[-1], 1)

    def test_roundtrip(self):
        lengths = {97: 1, 98: 3, 99: 3, 100: 3, 114: 3}
        self.assertEqual(read_header(write_header(11, lengths)), (11, lengths))

    def test_empty_file(self):
        self.assertEqual(read_header(write_header(0, {})), (0, {}))

    def test_longest_possible_codes(self):
        lengths = {symbol: min(symbol + 1, 255) for symbol in range(256)}
        self.assertEqual(read_header(write_header(1, lengths)), (1, lengths))

    def test_payload_after_header_is_ignored(self):
        data = write_header(1, {97: 1}) + b"\xff\xff"
        self.assertEqual(read_header(data), (1, {97: 1}))

    def test_short_header_is_rejected(self):
        with self.assertRaises(ValueError):
            read_header(write_header(0, {})[:-1])

    def test_missing_codes_are_rejected(self):
        with self.assertRaises(ValueError):
            read_header(write_header(5, {}))

    def test_impossible_lengths_are_rejected(self):
        with self.assertRaises(ValueError):
            read_header(write_header(3, {97: 1, 98: 1, 99: 1}))


if __name__ == "__main__":
    unittest.main()