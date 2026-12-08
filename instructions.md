# Week 04 Homework - More Multiprocessing Pool Methods

In class we learned how to launch multiple processes using the `multiprocessing.Pool` object.
Once we created this object (and the associated process pool), we used the `map` method to distribute tasks to all of the processes. 

Unfortunately, `Pool.map` only let's us use functions that take a single argument. If we have a function that takes multiple arguments, there are two ways this can become annoying:

1. only one argument needs to be distributed while all the rest remain fixed
2. multiple arguments need to be distributed

In this week's homework, you'll work with some strategies to solve these problems in a straightforward way.

## Files in this Directory

- `carbon_dating.py`: a simple radiocarbon-dating calculation and sequential example.
- `measurement_probabilities.py`: a sequential example estimating probabilities for measurement ranges.
- `wildfire.py`: a sequential wildfire simulation for the final exercise.
- `wildfire_instructor.py`: an instructor reference solution; remove it before distributing the assignment if students should not see it.
- `test_wildfire.py`: instructor checks for the wildfire model and reference solution; it requires `wildfire_instructor.py`.

## Assignment

For this homework, you'll need a Linux command line with your `hpc-python` environment loaded.

Be sure to commit and push all changes to the files in this directory.

### Fixing all but one argument

The `estimate_age` function in `carbon_dating.py` could be used to estimate the age of several samples at once. This function was written generally such that, for instance, a radioisotope other than carbon-14 could be used for dating. In the sample usage however, only carbon-14 is used. This means the `reference_ratio` and `half_life` variables can remain fixed.

We can used what are called [partial functions](https://www.pythontutorial.net/python-basics/python-partial-functions/) to fix all but one argument. Note that the "free" argument must be the first argument of the function we want to make into a partial.

For this assignment, you may either edit `carbon_dating.py` directly or import `estimate_age` into a new script. Make sure you commit whichever you edit. For this section, there's nothing you need to write in an `answers.md` file.

1. Create a partial function called `estimate_carbon14_age` that only accepts the `ratio` argument.
2. Setup a `multprocessing.Pool` and use `Pool.map` to distribute a set of `sample_ratios`.

### Distributing multiple arguments

The `probability_between_zscores` function in `measurement_probabilities.py` gives the probability that a normally distributed random value will be between a given lower and upper bound. This is useful for assessing "typical" results or establishing confidence intervals.

Calculating a wide set of probabilities means we must supply both a lower and upper bound. Unlike with the carbon dating example above, these are likely to vary so we must use something other than `functools.partial`.

Enter `multiprocessing.Pool.starmap`. Like `map`, this method takes a function and an iterable and distributes items in the iterable amongst a pool of processes. The advantage for `starmap` is that these items can themselves be lists or tuples; e.g. `iterable = [('a', 'b'), ('c', 'd')]`. The individual items will be passed in order to the function, so that `'a'` and `'c'` will be given to the first argument and `'b'` and `'d'` to the second.

For this assignment, you may either edit `measurement_probabilities.py` directly or import `probability_between_zscores` into a new script. Make sure you commit whichever you edit. For this section, there's nothing you need to write in an `answers.md` file.

### Designing your own solution

In `wildfire.py` is a simple toy model of a fire spreading randomly through a square forest.
It first generates several tree layouts, simulates the
spread of fire across each with various wind directions,
and then summarizes the results. Fixed seeds are used to keep the results reproducible.

Please put your answers to the assignment below in `answers.md`. 

1. Run and time `wildfire.py`. With the Linux command line, you can do this by adding the `time` command:
   `time python wildfire.py`. You'll see three measurements; we're interested in the "real" time (also called wall time, as in the clock on the wall). Record the runtime in `answers.md`.
2. Edit `wildfire.py` or create a new script that imports its functions.
   Parallelize the simulation using one `multiprocessing.Pool` for all three stages. 
   You'll need to decide how to distribute the arguments for each function;
   do not change the simulation's results. The order of the simulation results doesn't matter.
3. Run your parallel version. Make sure you compare the results to the serial version!
   Record the time your parallel version takes.
4. Explain your choice of pool method for each stage, including
   which arguments vary and which stay fixed. Describe how you checked your
   results, and discuss whether you expect every stage to benefit from parallelism.


## AI Disclosure

VSCode CoPilot was used to generate the example scenarios used in this assignment based on my decisions about what should be put into practice.