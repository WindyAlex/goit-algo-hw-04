Sorting Algorithms Comparison

Goal:
Compare execution time of three sorting algorithms:
- Insertion Sort
- Merge Sort
- Python built-in sort (Timsort)

Tests:
Algorithms were tested on arrays of sizes 1000, 5000, and 10000 with:
- random data
- already sorted data
- reversed data

Results:
- Insertion Sort is very fast on already sorted arrays but becomes extremely slow on large random and reversed arrays, which confirms its O(n²) time complexity.
- Merge Sort shows stable performance on all types of data, consistent with O(n log n) complexity, but is slower than Python’s built-in sort.
- Timsort is the fastest algorithm in all cases, especially on sorted and nearly sorted data.

Conclusion:
The combination of merge sort and insertion sort makes Timsort highly efficient in practice.  
This is why Python developers usually prefer built-in sorting functions instead of implementing custom algorithms.

---

Array size:  1000

Random data:
Insertion sort: 0.029015
Merge sort: 0.002979
Timsort: 7.7e-05

Sorted data:
Insertion sort: 0.000132
Merge sort: 0.002044
Timsort: 7e-06

Reversed data:
Insertion sort: 0.054764
Merge sort: 0.002069
Timsort: 8e-06

---

Array size:  5000

Random data:
Insertion sort: 0.75197
Merge sort: 0.018113
Timsort: 0.000437

Sorted data:
Insertion sort: 0.000684
Merge sort: 0.011538
Timsort: 4.3e-05

Reversed data:
Insertion sort: 1.468289
Merge sort: 0.011991
Timsort: 3.2e-05

---

Array size:  10000

Random data:
Insertion sort: 3.087247
Merge sort: 0.038567
Timsort: 0.000966

Sorted data:
Insertion sort: 0.001431
Merge sort: 0.024316
Timsort: 6.8e-05

Reversed data:
Insertion sort: 6.008236
Merge sort: 0.025345
Timsort: 7.1e-05