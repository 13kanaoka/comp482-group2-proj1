"""compress() and decompress(), glues the other modules together"""

from huffman.bitio import BitReader, BitWriter
from huffman.canonical import assign_codes
from huffman.container import HEADER_SIZE, read_header, write_header
from huffman.tree import code_lengths


def compress(data: bytes) -> bytes:
    """header followed by the packed codes"""
    lengths = code_lengths(data)
    codes = assign_codes(lengths)

    writer = BitWriter()
    for symbol in data:
        writer.write(*codes[symbol])

    return write_header(len(data), lengths) + writer.flush()


def _build_tree(codes: dict[int, tuple[int, int]]) -> list:
    """node = [zero child, one child], leaf = byte value"""
    root: list = [None, None]
    for symbol, (code, length) in codes.items():
        node = root
        # walk down every bit but the last, adding nodes as needed
        for shift in range(length - 1, 0, -1):
            bit = (code >> shift) & 1
            if node[bit] is None:
                node[bit] = [None, None]
            node = node[bit]
        node[code & 1] = symbol
    return root


def decompress(blob: bytes) -> bytes:
    """get the original bytes back, raise ValueError on a bad file"""
    original_length, lengths = read_header(blob)
    root = _build_tree(assign_codes(lengths))
    reader = BitReader(blob[HEADER_SIZE:])
    output = bytearray()

    # stop at the stored length so padding is never decoded
    try:
        for _ in range(original_length):
            node = root
            while isinstance(node, list):
                node = node[reader.read_bit()]
            if node is None:
                raise ValueError("file has a code that isn't in the header")
            output.append(node)
    except EOFError:
        raise ValueError("file is cut off") from None

    return bytes(output)