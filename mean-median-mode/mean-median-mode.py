from collections import Counter
import numpy as np

def mean_median_mode(x: list) -> dict:
    data = x.copy()
    # ---- 1. Mean -------------------------------------------------
    n = len(data)
    total = sum(data)
    mean = total / n

    # ---- 2. Median ----------------------------------------------
    sorted_data = sorted(data)
    if n % 2 == 1:                 # odd number of elements
        median = sorted_data[n // 2]
    else:                          # even number of elements
        median = (sorted_data[n // 2 - 1] + sorted_data[n // 2]) / 2

    # ---- 3. Mode ------------------------------------------------
    freq = Counter(data)
    max_freq = max(freq.values())
    # collect all values that have the maximum frequency
    candidates = [val for val, cnt in freq.items() if cnt == max_freq]
    # tie‑break: choose the smallest value among the candidates
    mode = min(candidates)

    return {"mean": mean, "median": median, "mode": mode}