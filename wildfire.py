"""Model wildfire spread across several randomly generated landscapes.

This is a simplified teaching model, not a prediction of real wildfire behavior.
"""

from collections import deque
from random import Random


WIND_DIRECTIONS = {
        "north": (-1, 0),
        "east": (0, 1),
        "south": (1, 0),
        "west": (0, -1),
    }

def generate_landscape(seed, size, tree_probability):
    """Generate a square grid of trees, with a tree at the ignition point."""
    rng = Random(seed)
    landscape = [
        [rng.random() < tree_probability for _ in range(size)]
        for _ in range(size)
    ]
    landscape[size // 2][size // 2] = True
    return landscape


def simulate_fire(landscape, wind_direction, seed):
    """Spread fire through neighboring trees; wind names its direction of travel.

    Each burning tree gets one chance to ignite each unburned neighboring tree.
    Spread probabilities are 0.85 downwind, 0.35 upwind, and 0.60 crosswind.
    The input landscape is not modified.
    """
    rng = Random(seed)
    wind_row, wind_column = WIND_DIRECTIONS[wind_direction]
    size = len(landscape)
    ignition = (size // 2, size // 2)
    burned = {ignition}
    burning = deque([ignition])

    while burning:
        row, column = burning.popleft()
        for row_step, column_step in WIND_DIRECTIONS.values():
            neighbor = (row + row_step, column + column_step)
            next_row, next_column = neighbor
            if not (0 <= next_row < size and 0 <= next_column < size):
                continue
            if not landscape[next_row][next_column] or neighbor in burned:
                continue

            if (row_step, column_step) == (wind_row, wind_column):
                probability = 0.85
            elif (row_step, column_step) == (-wind_row, -wind_column):
                probability = 0.35
            else:
                probability = 0.60

            if rng.random() < probability:
                burned.add(neighbor)
                burning.append(neighbor)

    tree_count = sum(sum(row) for row in landscape)
    return wind_direction, tree_count, len(burned)


def summarize_fire(result):
    """Format the number and percentage of trees burned in one scenario."""
    wind_direction, tree_count, burned_count = result
    return (
        f"Wind {wind_direction:5}: {burned_count:5} of {tree_count:5} trees burned "
        f"({100 * burned_count / tree_count:5.1f}%)"
    )


if __name__ == "__main__":
    landscape_size = 1200
    tree_probability = 0.85  # for spawning
    scenarios = [
        (101, "north", 201),  # landscape seed, wind direction, fire seed
        (102, "east", 202),
        (103, "south", 203),
        (104, "west", 204),
        (105, "north", 205),
        (106, "east", 206),
        (107, "south", 207),
        (108, "west", 208),
    ]

    # Each tuple contains a landscape seed, wind direction, and fire seed.
    landscape_seeds = [scenario[0] for scenario in scenarios]
    wind_directions = [scenario[1] for scenario in scenarios]
    fire_seeds = [scenario[2] for scenario in scenarios]

    landscapes = [
        generate_landscape(seed, landscape_size, tree_probability)
        for seed in landscape_seeds
    ]
    results = [
        simulate_fire(landscape, wind, seed)
        for landscape, wind, seed in zip(landscapes, wind_directions, fire_seeds)
    ]
    summaries = [summarize_fire(result) for result in results]

    for summary in summaries:
        print(summary)
