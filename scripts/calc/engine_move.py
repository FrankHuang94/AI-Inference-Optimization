"""Case 2.19.8: arithmetic behind the move of Superhuman's grammar service from its own vLLM servers to Databricks."""
WEEK = 7 * 24 * 3600
REQUESTS_WEEK, PEAK = 100e9, 200_000              # stated: about 100 billion requests a week; over 200,000 a second at the peak
BEFORE, AFTER = 750, 1200                         # requests a second for each H100, on the new engine only
FP8, FEEDING = 1.30, 1.20                         # stated: up to 30% from 8-bit numbers, 20% from several processes that feed the chip
SAME_NEW, SAME_OLD, CROSS = 99.85, 99.62, (94.21, 93.98)      # percent of answers that are exactly equal, slide 22

if __name__ == "__main__":
    print("gain", AFTER / BEFORE, "| two steps", round(FP8 * FEEDING, 2), "| left over", round(AFTER / BEFORE / FP8 / FEEDING, 3), "| without the 8-bit step", round(AFTER / BEFORE / FP8, 2))
    print("average requests a second", round(REQUESTS_WEEK / WEEK), "=", f"{REQUESTS_WEEK / WEEK / PEAK:.0%} of the stated peak")
    print("chips at the peak", round(PEAK / AFTER), "against", round(PEAK / BEFORE))
    d = 100 - sum(CROSS) / 2; own = (100 - SAME_NEW + 100 - SAME_OLD) / 2
    print("different answers: across engines", round(d, 1), "%, against itself", round(own, 2), "%, ratio", round(d / own))
