"""Case 2.19.1: Character.AI's cache and cost claims of June 2024, rebuilt from the parts that the company named."""
WINDOW, PERIOD = 1024, 6                       # most layers look back 1,024 tokens; one layer in six sees everything
HEADS = 8                                      # one shared set of notes against eight in the usual open model
SHARE = (2, 3)                                 # neighboring layers share notes: two to three times fewer
HISTORY = 5600                                 # tokens in an average request, from a test of January 2026
SWORN = {"2nd half 2024": (7.4 / 12, 13.8), "2025": (23.6 / 12, 10.0), "Aug 2026": (5.3, 7.0)}      # million dollars a month: revenue, compute; sworn declaration, 13 October 2026. 2024 revenue is the average of the year


def windows(tokens):
    """How many times smaller the notes get when five layers in six forget everything older than the window."""
    full = PERIOD * tokens
    return full / (tokens + (PERIOD - 1) * min(tokens, WINDOW))


def smaller(tokens):
    return tuple(HEADS * s * windows(tokens) for s in SHARE)


if __name__ == "__main__":
    for t in (1024, 4096, HISTORY, 8192, 32768):
        print(t, "windows alone", round(windows(t), 2), "| all three", [round(x) for x in smaller(t)])
    print("20,000 a second against 6.3 million a minute:", f"{20000 / (6.3e6 / 60):.1%}", "| against 5 trillion a year:", f"{20000 / (5e12 / 31.536e6):.1%}")
    print("4.75 billion / 365 million =", round(4750 / 365, 1))
    q = HISTORY * .25e-6 + 140 * 1.25e-6; hit = HISTORY * (.95 * .03e-6 + .05 * .30e-6) + 140 * 1.25e-6
    print("Claude 3 Haiku, one request:", round(q, 6), "without a cache,", round(hit, 6), "with 95% hits:", round(q / hit, 1), "times; 13.5 becomes", round(13.5 / (q / hit), 1))
    for k, (r, c) in SWORN.items():
        print(k, f"revenue covers {r / c:.0%} of compute")
