"""header: original length (8 bytes, big endian) + 256 code lengths"""

import struct

HEADER = struct.Struct(">Q256B")
HEADER_SIZE = HEADER.size


def write_header(original_length: int, lengths: dict[int, int]) -> bytes:
    """pack the header, 0 means the byte is absent"""
    table = [lengths.get(symbol, 0) for symbol in range(256)]
    return HEADER.pack(original_length, *table)


def read_header(data: bytes) -> tuple[int, dict[int, int]]:
    """get (original length, code lengths) from the start of data"""
    if len(data) < HEADER_SIZE:
        raise ValueError("file is too short to have a header")

    original_length, *table = HEADER.unpack_from(data)
    lengths = {symbol: length for symbol, length in enumerate(table) if length}

    if original_length and not lengths:
        raise ValueError("header has no codes")

    # kraft inequality, scaled by 2^255 to stay in integers
    if sum(1 << (255 - length) for length in lengths.values()) > 1 << 255:
        raise ValueError("header has impossible code lengths")

    return original_length, lengths