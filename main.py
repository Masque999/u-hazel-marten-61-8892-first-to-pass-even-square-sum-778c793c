"""First-to-Pass Even-Square Sum.

Reads the single input file handed to the entry and writes the sum of
the squares of its even integers.  Odd integers (including negative
odd integers) are ignored, zero contributes nothing, and negative
even integers contribute their positive square.  Python's exact
integers handle values far beyond 64 bits, up to the stated
1,000-digit bound.
"""

import os


def even_square_sum(data):
    """Return the sum of squares of the even integers in *data*.

    *data* is the raw bytes of one line of space-separated decimal
    integers.  Parity is read from each token's last digit, so odd
    integers -- however large -- never need to be converted at all.
    The ASCII code of a digit has the same parity as the digit
    itself ('0' is 48), which makes that check a single bit test.
    """
    total = 0
    # A bounded cache: inputs drawn from a few distinct values repeat
    # each one thousands of times, so remembering a square pays off,
    # while the bound keeps a mostly-unique input from filling memory
    # with entries that will never be looked up again.
    squares = {}
    for token in data.split():
        if token[-1] & 1:
            continue
        square = squares.get(token)
        if square is None:
            value = int(token)
            square = value * value
            if len(squares) < 4096:
                squares[token] = square
        total += square
    return total


def main():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"

    names = sorted(name for name in os.listdir(input_dir)
                   if name.endswith(".in"))
    if not names:
        names = sorted(os.listdir(input_dir))
    name = names[0]

    with open(os.path.join(input_dir, name), "rb") as handle:
        data = handle.read()

    answer = even_square_sum(data)

    os.makedirs(output_dir, exist_ok=True)
    stem = name[:-3] if name.endswith(".in") else name
    out_path = os.path.join(output_dir, stem + ".out")
    with open(out_path, "w", encoding="ascii", newline="\n") as handle:
        handle.write(str(answer))
        handle.write("\n")


if __name__ == "__main__":
    main()
