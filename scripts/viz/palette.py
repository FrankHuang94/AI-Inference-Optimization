"""One visual language for the whole repo. The same color always means the same thing.

Hues come from a palette validated for color-blind separation; see docs/reference/visual-style.md.
"""
COMPUTE = "#257de0"   # blue: arithmetic on the chip, compute-bound work, prefill
MEMORY = "#00b894"    # aqua: memory size and memory bandwidth, KV cache, decode
NETWORK = "#6a4ce2"   # violet: links between chips, machines and storage
MONEY = "#f47230"     # orange: cost, price, revenue, valuation
DRAFT = "#f2a600"     # yellow: guesses and work that may be thrown away
WAIT = "#a9a9a9"      # gray: idle or waiting time
GOOD = "#008a17"      # green: accepted, finished, useful output
BAD = "#ec4647"       # red: rejected, failed, wasted
INK, INK2, INK3 = "#191919", "#555555", "#8a8a8a"
SURFACE, PANEL, GRID = "#ffffff", "#f5f6f8", "#e4e6ea"
TINT = {COMPUTE: "#e3effc", MEMORY: "#dcf5ef", NETWORK: "#e9e4fb", MONEY: "#fdeadf", DRAFT: "#fdf1d3",
        WAIT: "#eeeeee", GOOD: "#dcf0df", BAD: "#fce1e1", INK: "#eceef1"}
MEANING = [(COMPUTE, "Compute"), (MEMORY, "Memory"), (NETWORK, "Network"), (WAIT, "Waiting"),
           (MONEY, "Money"), (DRAFT, "Guess / draft"), (GOOD, "Kept / done"), (BAD, "Rejected / failed")]
