"""code lengths -> canonical huffman codes"""


def assign_codes(lengths: dict[int, int]) -> dict[int, tuple[int, int]]:
    """get (code, length) for every byte in lengths"""
    codes: dict[int, tuple[int, int]] = {}
    code = 0
    previous_length = 0

    # shortest first, ties go by byte value
    for symbol, length in sorted(lengths.items(), key=lambda item: (item[1], item[0])):
        # pad with zeros when codes get longer
        code <<= length - previous_length
        codes[symbol] = (code, length)
        code += 1
        previous_length = length

    return codes