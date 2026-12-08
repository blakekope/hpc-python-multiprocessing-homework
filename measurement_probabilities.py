"""Estimate probabilities for ranges of normally distributed measurements."""

from math import exp, pi, sqrt


def probability_between_zscores(lower_bound, upper_bound):
    """Approximate the standard normal probability between two z-scores."""
    if lower_bound > upper_bound:
        raise ValueError("The lower bound must not exceed the upper bound")

    num_steps = 200_000
    step = (upper_bound - lower_bound) / num_steps
    density_sum = sum(
        exp(-0.5 * (lower_bound + (i + 0.5) * step) ** 2)
        for i in range(num_steps)
    )
    return density_sum * step / sqrt(2 * pi)


if __name__ == "__main__":
    # Bounds are measured in standard deviations from the mean.
    ranges = [(-2, -1), (-1, 0), (0, 1), (1, 2)]

    probabilities = [
        probability_between_zscores(lower, upper) for lower, upper in ranges
    ]

    for (lower, upper), probability in zip(ranges, probabilities):
        print(f"{lower:+} to {upper:+} standard deviations: {probability:.6f}")
