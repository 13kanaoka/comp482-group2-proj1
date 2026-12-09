import random
import unittest
from collections import Counter

from huffman.tree import code_lengths


def total_bits(data, lengths):
    return sum(freq * lengths[symbol] for symbol, freq in Counter(data).items())


class CodeLengthsTest(unittest.TestCase):
    def test_empty_input(self):
        self.assertEqual(code_lengths(b""), {})

    def test_single_distinct_byte_gets_one_bit(self):
        self.assertEqual(code_lengths(b"a"), {ord("a"): 1})
        self.assertEqual(code_lengths(b"aaaa"), {ord("a"): 1})

    def test_two_distinct_bytes(self):
        self.assertEqual(code_lengths(b"aaab"), {ord("a"): 1, ord("b"): 1})

    def test_abracadabra(self):
        data = b"abracadabra"
        lengths = code_lengths(data)

        self.assertEqual(set(lengths), set(data))
        self.assertEqual(total_bits(data, lengths), 23)
        # Ties allow several optimal trees, so don't assert exact lengths.
        self.assertEqual(lengths[ord("a")], min(lengths.values()))
        self.assertEqual(lengths[ord("c")], max(lengths.values()))
        self.assertEqual(lengths[ord("d")], max(lengths.values()))

    def test_all_byte_values_equally_often(self):
        self.assertEqual(code_lengths(bytes(range(256))), {b: 8 for b in range(256)})

    def test_random_data_gives_a_complete_code(self):
        data = random.Random(482).randbytes(10_000)
        lengths = code_lengths(data)

        self.assertEqual(set(lengths), set(data))
        # Kraft equality: a full binary tree leaves no code space unused.
        self.assertEqual(sum(2.0 ** -n for n in lengths.values()), 1.0)


if __name__ == "__main__":
    unittest.main()