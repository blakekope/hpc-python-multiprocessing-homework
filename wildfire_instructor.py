"""Instructor reference solution for the wildfire multiprocessing exercise."""

from functools import partial
from multiprocessing import Pool

from wildfire import (
    generate_landscape,
    simulate_fire,
    summarize_fire,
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

    landscape_seeds = [scenario[0] for scenario in scenarios]
    wind_directions = [scenario[1] for scenario in scenarios]
    fire_seeds = [scenario[2] for scenario in scenarios]

    make_landscape = partial(
        generate_landscape, size=landscape_size, tree_probability=tree_probability
    )
    with Pool(processes=4) as pool:
        landscapes = pool.map(make_landscape, landscape_seeds)
        results = pool.starmap(
            simulate_fire, zip(landscapes, wind_directions, fire_seeds)
        )
        summaries = pool.map(summarize_fire, results)

    for summary in summaries:
        print(summary)
