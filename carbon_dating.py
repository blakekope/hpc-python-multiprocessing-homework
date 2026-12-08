"""Estimate uncalibrated radiocarbon ages for a set of samples."""

from math import log


def estimate_age(sample_ratio, reference_ratio, half_life):
    """Estimate age in years from a sample's and reference's carbon-14 ratios.

    Both ratios must use the same units; half_life is in years. This simple
    exponential-decay model does not account for calibration or measurement
    uncertainty.
    """
    if sample_ratio <= 0 or reference_ratio <= 0 or half_life <= 0:
        raise ValueError("Ratios and half-life must be positive")

    return half_life * log(reference_ratio / sample_ratio) / log(2)


# If we're running this file directly, run the following example
# (this code block *won't* run if we e.g. from carbon_dating import estimate_age)
if __name__ == "__main__":
    # Ratios here are normalized to a modern reference value of 1.0.
    sample_ratios = [0.8, 0.5, 0.25, 0.1]
    reference_ratio = 1.0
    carbon_14_half_life = 5730  # years

    for ratio in sample_ratios:
        age = estimate_age(ratio, reference_ratio, carbon_14_half_life)
        print(f"Sample ratio {ratio:.2f}: {age:.0f} years")
