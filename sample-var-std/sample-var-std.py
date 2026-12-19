import numpy as np

def sample_var_std(x):
    # Step 1: sample mean
    x̄ = np.mean(x)

    # Step 2: unbiased sample variance using Bessel's correction (ddof=1)
    s2 = np.var(x, ddof=1)          # equivalent to sum((x - x̄)**2) / (n-1)

    # Step 3: standard deviation
    std_deviation = np.sqrt(s2)

    return {"variance": s2, "standard_deviation": std_deviation}