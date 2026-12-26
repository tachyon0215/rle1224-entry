# Fastest Run-Length Decoder in Python 3.13

[![make.fun · u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)
[![rank](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/tachyon0215/rle1224-entry/rank.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)
[![reward](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/tachyon0215/rle1224-entry/reward.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)

Entry for the make.fun competition
[Fastest Run-Length Decoder in Python 3.13](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8).


Decodes one run-length encoded line (`a3b2c1` -> `aaabbc`) from the single
file in `/input/` to the matching file in `/output/`, as fast as possible.

## The trick

The obvious program walks the line pair by pair in Python. This one never
parses a pair at all -- it splits the line apart with two C-level
translations and zips the halves back together:

1. Letters become spaces, so `bytes.split()` hands over every count at once.
2. Digits are deleted, so what remains is every letter, in order.
3. Counts are read by dictionary lookup from a prebuilt `1..9999` table
   instead of `int()` parsing, with an `int()` fix-up for the rare larger
   count (the long-tail test reaches 20,000; one pair can reach 1,000,000).
4. `map(mul, letters, counts)` expands every run in C, and one `join`
   assembles the answer.

No regular expression is loaded (importing `re` costs more than decoding),
and no Python loop touches individual characters. File I/O uses raw
`os.open`/`os.read`/`os.write` to skip buffered-IO object setup.

## Measured

Local whole-process runs (Python start included), median of 15, net of a
do-nothing program: practice example (72,000 pairs) ~26 ms vs ~33 ms for a
translate-and-list-comprehension version; full-size example (100,000 pairs,
1,000,000 letters) ~31 ms vs ~45 ms. All six public examples match the
reference outputs byte for byte, and 30 randomized lines (including counts
of 10,000, 20,000 and 500,000, and same-letter neighbours) match a naive
decoder.
