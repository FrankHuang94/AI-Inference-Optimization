"""Case study on the Anyscale page: what its own move from Claude to GLM-5.3 saves, and at which price of a chip.

Inputs: Anyscale's post of 10 December 2026, https://www.anyscale.com/blog/migrating-claude-code-traffic
Prices for a million tokens (stored, new, written) are those of the post. Our own steps: the same sum with two cheaper sellers of GLM-5.3 (data/prices.csv, row w-pr-di-01,
and data/calc/modular_own_vs_openrouter.csv), and with Anyscale's own prices for the machine (data/calc/anyscale_fee.csv).
"""
CACHED, RATIO, SPEED = .95, 142, 64.3   # share of the text read from the cache; tokens read for each one written; tokens written a second for each chip
PRICES = {"Claude Opus 5.5": (.20, 5.00, 20.00), "GLM-5.3, list price of its maker": (.26, 1.40, 4.40), "GLM-5.3 at DeepInfra": (.125, .5625, 2.50), "GLM-5.3 at Modular on OpenRouter": (.10, .60, 1.80)}
CHIP = {"price in the post, reserved for a year": 5.50, "the same with Anyscale's listed fee for the customer's own cloud": 5.50 + 28.48 / 8, "Anyscale's own list price by the hour, 8 B200 on AWS": 142.42 / 8}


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
        c = own(p); print(f"own chips at ${p:.2f} an hour ({k}): ${c:.3f}; {b['Claude Opus 5.5'] / c:.2f} times cheaper than Opus; break-even use {100 * c / b['Claude Opus 5.5']:.0f}% against Opus, {100 * c / b['GLM-5.3, list price of its maker']:.0f}% against the maker of the model")
    print(f"Handshake: 9,600 x 3,600 = {9600 * 3600 / 1e6:.1f} million an hour; $2.00 / 35 = ${2 / 35:.3f} a million")
