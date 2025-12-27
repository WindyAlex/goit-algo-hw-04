import random
import timeit

from sorting_algorithms import insertion_sort, merge_sort, timsort


def main():
    sizes = [1000, 5000, 10000]

    for n in sizes:
        print("\nArray size: ", n)

        random_data = [random.randint(0, n * 10) for _ in range(n)]
        sorted_data = list(range(n))
        reversed_data = list(range(n, 0, -1))

        print("\nRandom data:")
        print("Insertion sort:", round(timeit.timeit(
            lambda: insertion_sort(random_data), number=1), 6))
        print("Merge sort:", round(timeit.timeit(
            lambda: merge_sort(random_data), number=1), 6))
        print("Timsort:", round(timeit.timeit(
            lambda: timsort(random_data), number=1), 6))

        print("\nSorted data:")
        print("Insertion sort:", round(timeit.timeit(
            lambda: insertion_sort(sorted_data), number=1), 6))
        print("Merge sort:", round(timeit.timeit(
            lambda: merge_sort(sorted_data), number=1), 6))
        print("Timsort:", round(timeit.timeit(
            lambda: timsort(sorted_data), number=1), 6))

        print("\nReversed data:")
        print("Insertion sort:", round(timeit.timeit(
            lambda: insertion_sort(reversed_data), number=1), 6))
        print("Merge sort:", round(timeit.timeit(
            lambda: merge_sort(reversed_data), number=1), 6))
        print("Timsort:", round(timeit.timeit(
            lambda: timsort(reversed_data), number=1), 6))


main()
