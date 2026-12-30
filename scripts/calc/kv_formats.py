"""Size of the KV cache in several number formats, scales included. Used on card 2.4.

Setup: Llama 3.3 70B (80 layers, 8 key/value heads of 128 numbers, 141.1 GB of weights) on four NVIDIA H100. 92% of memory is used: vLLM's default until 0.33, when 8% was left for working memory.
"""
LAYERS, HEADS, NUMBERS = 80, 8, 128
WEIGHTS_GB, CHIPS, CHIP_GB, SHARE = 141.1, 4, 80, .92


def pair_bytes(fmt: str, n: int = NUMBERS) -> float:
    """Bytes for one key and one value of one head."""
    return {
        "16-bit": 2 * n * 2,
        "FP8": 2 * n,
        "NVFP4": 2 * (n // 2 + n // 16),                    # 4 bits for each number, and one 8-bit scale for every 16
        "TurboQuant 4-bit": n // 2 + 2 + n // 2 + 4,        # key: codes and a length; value: codes, a scale and an offset (vLLM 0.36.0, turboquant/config.py)
        "TurboQuant 3-bit": n * 3 // 8 + 2 + n * 3 // 8 + 4,
        "KIVI 2-bit": 2 * (n // 4 + n // 32 * 4),           # groups of 32, each with a scale and a minimum in 16 bits
    }[fmt]


def token_bytes(fmt: str, layers: int = LAYERS, heads: int = HEADS) -> float:
    """Bytes for one token in the whole model. vLLM keeps the first two and last two layers in 16 bits for TurboQuant."""
    full = 4 if fmt.startswith("TurboQuant") else 0
    return heads * ((layers - full) * pair_bytes(fmt) + full * pair_bytes("16-bit"))


def users(fmt: str, tokens: int = 10_000) -> int:
    room = CHIPS * CHIP_GB * SHARE - WEIGHTS_GB
    return int(room * 1e9 // (token_bytes(fmt) * tokens))


FORMATS = ["16-bit", "FP8", "NVFP4", "TurboQuant 4-bit", "TurboQuant 3-bit", "KIVI 2-bit"]

if __name__ == "__main__":
    for f in FORMATS:
        print(f"{f:>17}: {pair_bytes(f):>4} bytes a pair, {token_bytes(f):>9,.0f} a token, {token_bytes('16-bit') / token_bytes(f):.2f} times the room, {users(f)} users with 10,000 tokens")
