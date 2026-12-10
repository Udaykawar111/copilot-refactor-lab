"""Utility functions for sorting and arithmetic operations."""


def bubble_sort(values):
    """Sort comparable values in ascending order in place.

    Args:
        values: A mutable list of mutually comparable values.

    Returns:
        The sorted list.
    """
    for end in range(len(values) - 1, 0, -1):
        swapped = False
        for index in range(end):
            if values[index] > values[index + 1]:
                values[index], values[index + 1] = values[index + 1], values[index]
                swapped = True
        if not swapped:
            break
    return values


def sum_of_squares(numbers):
    """Return the sum of the squares of the numbers.

    Args:
        numbers: An iterable of numbers.

    Returns:
        The sum of each number multiplied by itself.
    """
    return sum(number * number for number in numbers)