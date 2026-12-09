import random
import unittest

from huffman.canonical import assign_codes
from huffman.tree import code_lengths


def as_bits(codes):
    return {symbol: format(code, f"0{length}b") for symbol, (code, length) in codes.items()}


class AssignCodesTest(unittest.TestCase):
    def test_empty(self):
        self.assertEqual(assign_codes({}), {})

    def test_single_symbol(self):
        self.assertEqual(assign_codes({97: 1}), {97: (0, 1)})

    def test_abracadabra(self):
        lengths = {ord(c): n for c, n in zip("abcdr", (1, 3, 3, 3, 3))}
        expected = {ord(c): bits for c, bits in zip("abcdr", ("0", "100", "101", "110", "111"))}
        self.assertEqual(as_bits(assign_codes(lengths)), expected)

    def test_length_jumps_by_more_than_one(self):
        lengths = {0: 1, 1: 3, 2: 3, 3: 3, 4: 3}
        self.assertEqual(as_bits(assign_codes(lengths))[1], "100")

    def test_input_order_does_not_matter(self):
        lengths = {99: 2, 97: 2, 100: 2, 98: 2}
        self.assertEqual(assign_codes(lengths), assign_codes(dict(sorted(lengths.items()))))

    def test_no_code_is_a_prefix_of_another(self):
        data = random.Random(482).choices(range(256), weights=range(1, 257), k=10_000)
        lengths = code_lengths(bytes(data))
        codes = assign_codes(lengths)
        self.assertEqual({s: n for s, (_, n) in codes.items()}, lengths)

        # after sorting, a prefix would sit right before a code that extends it
        bits = sorted(as_bits(codes).values())
        for first, second in zip(bits, bits[1:]):
            self.assertFalse(second.startswith(first))


if __name__ == "__main__":
    unittest.main()