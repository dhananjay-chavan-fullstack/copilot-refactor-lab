"""Utility functions for sorting values and calculating sums."""


def bubble_sort(values):
    """Sort a list in ascending order in place.

    Args:
        values: The sequence values to sort.

    Returns:
        The sorted list.
    """
    for end in range(len(values) - 1, 0, -1):
        swapped = False

        for index in range(end):
            if values[index] > values[index + 1]:
                values[index], values[index + 1] = (
                    values[index + 1],
                    values[index],
                )
                swapped = True

        if not swapped:
            break

    return values


def sum_of_squares(numbers):
    """Return the sum of the squares of all numbers.

    Args:
        numbers: An iterable of numeric values.

    Returns:
        The sum of each number multiplied by itself.
    """
    return sum(n * n for n in numbers)

