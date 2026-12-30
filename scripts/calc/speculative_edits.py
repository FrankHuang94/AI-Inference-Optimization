"""Case 2.19.4: speculative edits (Cursor and Fireworks, May 2024).

Speeds are characters of the finished file for each second of waiting, read from the charts in the post or printed there.
rewrite() is our model: the original file is the guess, copied in chunks; changed text is written one token at a time.
"""
OFF, ON, TURBO, TURBO_SPEC, OPUS_DIFF, GPT4O_DIFF = 268, 3456, 64, 367, 772, 2476
CHARS = 3.5                                   # characters in a token: 3,500 a second = 1,000 tokens a second
FILE = 4000                                   # tokens in a 400-line file, about 10 to a line
READING, CHUNK = .7, 64                       # assumed: seconds to read the prompt, tokens in one guess


def rewrite(changed, reading=READING, chunk=CHUNK):
    """Speed-up over writing the whole file token by token, if a share of the file has to be written singly."""
    slow = FILE * CHARS / OFF; step = (slow - reading) / FILE
    return slow / (reading + step * ((1 - changed) * FILE / chunk + changed * FILE))


def server(chips, weights=140e9, useful=1.3e12):
    """One user, 16-bit Llama 2 70B: useful memory speed of the chips divided by the weights. Cursor's own formula, July 2023."""
    return chips * useful / weights


if __name__ == "__main__":
    for n, v in (("same model without guessing", OFF), ("GPT-4 Turbo with speculative edits", TURBO_SPEC), ("next fastest on the chart, Opus writing diffs", OPUS_DIFF), ("left off the chart, GPT-4o writing diffs", GPT4O_DIFF)):
        print(f"{ON} against {v}, {n}: {ON / v:.1f}")
    print("400 lines:", round(FILE * CHARS / OFF), "s without,", round(FILE * CHARS / ON, 1), "s with; tokens a second", round(ON / CHARS), "and", round(OFF / CHARS))
    print(f"at most {OFF / ON:.1%} of the tokens can have been written singly")
    for c in (0, .02, .05, .1, .25, .5, 1):
        print(f"{c:.0%} changed: {rewrite(c):.1f} times")
    print("8 H100 chips by the same formula, 3.35 against 2.0 TB/s:", round(server(8, useful=1.3e12 * 3.35 / 2.0), 0))
    print("2 chips:", round(server(2), 1), "tokens/s (measured 19.1); 8 chips:", round(server(8), 1), "; baseline of 2024:", round(OFF / CHARS, 1))
