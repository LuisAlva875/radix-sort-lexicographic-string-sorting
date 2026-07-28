# Radix Sort Lexicographic String Sorting

Implementation of a lexicographic string sorting algorithm using Radix Sort and Counting Sort in Python.

This project evaluates the behavior of Radix Sort when applied to character sequences, using a stable Counting Sort algorithm to process each character position from the least significant column to the most significant column.

The implementation sorts a list of names alphabetically by analyzing individual character positions.

---

## Features

- Radix Sort implementation for strings
- Counting Sort implementation as a stable subroutine
- Lexicographic ordering of text data
- Character-based sorting using ASCII codes
- Support for strings with different lengths
- Handling of missing characters during comparison

---

## Algorithms

### Counting Sort

Counting Sort is used as the internal sorting algorithm for each character position.

The implementation uses:

- Character frequency counting
- Cumulative position calculation
- Stable ordering process
- Reverse iteration to preserve element order

The algorithm converts characters into numerical values using ASCII codes to determine their sorting position.

---

### Radix Sort

Radix Sort processes strings character by character, starting from the last position and moving toward the first position.

The implementation evaluates:

- Maximum string length detection
- Character position comparison
- Lexicographic ordering
- Stable sorting through multiple passes

Evaluated data:

- Names with different lengths
- Alphabetical ordering of strings

---

## Performance Metrics

The program reports:

- Original unordered list
- Final sorted list

Example:

```text
>>> RADIX SORT LEXICOGRAFICO<<<


Lista Desordenada

['Juan', 'Jose Luis', 'Maria', 'Francisco']


Lista Ordenada

['Alejandro', 'Antonio', 'Daniela', 'Francisco']
```

---

## Technologies

- Python 3
- ord()
- random
- Standard Python lists

---

## Project Structure

```text
radix-sort-lexicographic-string-sorting/
│
├── assets/
│   └── images/
│       ├── execution_example.jpg
│       ├── unordered_list.jpg
│       └── sorted_list.jpg
│
├── radix_sort_lexicographic.py
├── LICENSE
├── .gitignore
└── README.md
```

---

# Screenshots

## Program Execution

![Execution Example](assets/images/execution_example.jpg)

---

## Unordered List

![Unordered List](assets/images/unordered_list.jpg)

---

## Sorted List

![Sorted List](assets/images/sorted_list.jpg)

---

## Educational Objectives

This project was developed to study the application of sorting algorithms on non-numerical data.

The implementation analyzes:

- Radix Sort applied to strings
- Counting Sort as a stable sorting method
- Character-based ordering
- Lexicographic sorting principles
- Handling of variable-length strings

---

## Notes

The algorithm processes strings according to character positions using ASCII values.

The implementation includes support for strings with different lengths by considering missing characters as a lower-order value during the sorting process.

The project focuses on understanding the internal behavior of Radix Sort applied to textual information.

---

## Author

**Jose Luis Alva Salazar**

Computer Systems Engineering

GitHub Portfolio Project
