"""command line: python -m huffman compress|decompress in out"""

import argparse
import sys
from pathlib import Path

from huffman.codec import compress, decompress


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="python -m huffman", description="huffman file compressor")
    parser.add_argument("command", choices=["compress", "decompress"])
    parser.add_argument("input", type=Path, help="file to read")
    parser.add_argument("output", type=Path, help="file to write, replaced if it exists")
    args = parser.parse_args(argv)

    run = compress if args.command == "compress" else decompress

    # finish the work before writing, so a bad input leaves no output
    try:
        data = args.input.read_bytes()
        result = run(data)
        args.output.write_bytes(result)
    except (OSError, ValueError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 1

    print(f"{args.input} ({len(data):,} bytes) -> {args.output} ({len(result):,} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())