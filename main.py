"""Run-length decoder that never parses a pair.

The reversal: instead of walking letter-count pairs in Python, two C-level
translations split the line apart -- letters become spaces so split() hands
over every count at once, and digits are deleted so what remains is every
letter in order. Counts are then read by dictionary lookup rather than
int() parsing (a prebuilt table for 1..9999, with an int() fix-up for the
rare larger count), and map(mul, ...) expands each run in C. No regular
expression is loaded; no Python loop touches individual characters.
"""
from operator import mul
from os import close, listdir, open as os_open, read, write

name = listdir("/input")[0]
fd = os_open("/input/" + name, 0)
data = read(fd, 1048576)
close(fd)

counts_b = data.translate(
    bytes.maketrans(b"abcdefghijklmnopqrstuvwxyz\n", b" " * 27)
).split()
if len(data) > 10000:
    table = {str(i).encode(): i for i in range(1, 10000)}
    try:
        counts = list(map(table.__getitem__, counts_b))
    except KeyError:
        counts = list(map(table.get, counts_b))
        for i, c in enumerate(counts):
            if c is None:
                counts[i] = int(counts_b[i])
else:
    counts = map(int, counts_b)

letters = map(
    [bytes([i]) for i in range(256)].__getitem__,
    data.translate(None, b"0123456789\n"),
)
out = b"".join(map(mul, letters, counts)) + b"\n"

fd = os_open("/output/" + name[:-3] + ".out", 577, 0o644)
write(fd, out)
close(fd)
