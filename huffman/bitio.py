"""pack codes into bytes and read them back, msb first"""
class BitWriter:
    def __init__(self) -> None:
        self._output = bytearray()
        self._buffer = 0
        self._count = 0

    def write(self, code: int, length: int) -> None:
        """append the low `length` bits of code"""
        self._buffer = (self._buffer << length) | code
        self._count += length

        # move every full byte to the output
        while self._count >= 8:
            self._count -= 8
            self._output.append(self._buffer >> self._count)
            self._buffer &= (1 << self._count) - 1

    def flush(self) -> bytes:
        """get everything written, last byte padded with zeros"""
        if self._count == 0:
            return bytes(self._output)
        return bytes(self._output) + bytes([self._buffer << (8 - self._count)])


class BitReader:
    def __init__(self, data: bytes) -> None:
        self._data = data
        self._position = 0

    def read_bit(self) -> int:
        """get the next bit, raise EOFError when there are none left"""
        index, offset = divmod(self._position, 8)
        if index >= len(self._data):
            raise EOFError("ran out of bits")

        self._position += 1
        return (self._data[index] >> (7 - offset)) & 1