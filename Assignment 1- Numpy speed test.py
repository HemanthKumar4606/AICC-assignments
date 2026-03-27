"""
Assignment Name: NumPy Speed Test
Description: Compare Python lists vs NumPy arrays with 1M numbers,
measure execution time, and print observations.
"""

import time
import numpy as np


def python_list_test():
    start = time.time()

    data = list(range(1_000_000))
    squared = [x * x for x in data]

    end = time.time()
    return end - start


def numpy_array_test():
    start = time.time()

    data = np.arange(1_000_000)
    squared = data * data

    end = time.time()
    return end - start


def main():
    print("Running speed test...\n")

    list_time = python_list_test()
    numpy_time = numpy_array_test()

    print(f"Python List Time: {list_time:.6f} seconds")
    print(f"NumPy Array Time: {numpy_time:.6f} seconds")

    print("\n--- Observations ---")
    print("1. NumPy arrays are faster than Python lists for large numerical operations.")
    print("2. NumPy uses vectorized operations, reducing the need for loops.")
    print("3. Python lists are slower because they process elements one by one.")


if __name__ == "__main__":
    main()
