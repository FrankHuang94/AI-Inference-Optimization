"""Case study on the Anyscale page: what its own move from Claude to GLM-5.3 saves, and at which price of a chip.

Inputs: Anyscale's post of 10 December 2026, https://www.anyscale.com/blog/migrating-claude-code-traffic
Prices for a million tokens (stored, new, written) are those of the post. Our own step is the last one: the same sum with Anyscale's own list price for the machine.
"""
CACHED, RATIO, SPEED = .95, 142, 64.3   # share of the text read from the cache; tokens read for each one written; tokens written a second for each chip
PRICES = {"Claude Opus 5.5": (.20, 5.00, 20.00), "GLM-5.3 from a seller": (.26, 1.40, 4.40)}
CHIP = {"price in the post": 5.50, "Anyscale's own list price, 8 B200 on AWS": 142.42 / 8}


def blend(stored, new, written):
    """Dollars for a million tokens, read and written together."""
    return (RATIO * (CACHED * stored + (1 - CACHED) * new) + written) / (RATIO + 1)


def own(chip_hour):
    """Dollars for a million tokens on an own chip that is always busy."""
    return chip_hour / (SPEED * 3600 * (RATIO + 1) / 1e6)


if __name__ == "__main__":
    b = {k: blend(*v) for k, v in PRICES.items()}
    for k, v in b.items():
        print(f"{k}: ${v:.3f}")
    for k, p in CHIP.items():
        c = own(p); print(f"own chips at ${p:.2f} an hour ({k}): ${c:.3f}; {b['Claude Opus 5.5'] / c:.2f} times cheaper than Opus; break-even use {100 * c / b['Claude Opus 5.5']:.0f}% against Opus, {100 * c / b['GLM-5.3 from a seller']:.0f}% against the seller")
    print(f"Handshake: 9,600 x 3,600 = {9600 * 3600 / 1e6:.1f} million an hour; $2.00 / 35 = ${2 / 35:.3f} a million")
