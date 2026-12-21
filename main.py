"""Sum of squares of the even integers in one input line.

The grader places a single ``<id>.in`` file in the input directory
(``/input`` by default) and expects the answer in ``<id>.out`` in the
output directory (``/output`` by default).  The directories can be
overridden with the MAKEFUN_INPUT_DIR / MAKEFUN_OUTPUT_DIR environment
variables, which is how the program is tested locally.

Input: one line of 1 to 500,000 space-separated decimal integers,
each up to 1,000 digits, possibly negative.  Output: the sum of the
squares of the even integers (zero and negative evens included, odd
integers ignored) as one decimal integer line.  Python's arbitrary
precision integers keep every value exact -- no floats anywhere.
"""

import os


def main():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

    # The input directory holds exactly one test file.
    name = os.listdir(input_dir)[0]
    with open(os.path.join(input_dir, name), "rb") as handle:
        tokens = handle.read().split()

    # Parity is decided by the last decimal digit, and the ASCII codes
    # of '0'..'9' alternate even/odd, so an even integer's token ends
    # in a byte with a clear low bit.  Checking that first lets odd
    # tokens -- including 1,000-digit ones -- be skipped without ever
    # paying to convert them to integers.
    total = 0
    for token in tokens:
        if not token[-1] & 1:
            value = int(token)
            total += value * value

    os.makedirs(output_dir, exist_ok=True)
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open(os.path.join(output_dir, out_name), "w") as handle:
        handle.write(str(total) + "\n")


if __name__ == "__main__":
    main()
