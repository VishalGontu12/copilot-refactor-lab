def bubble_sort(values):
    """Return a new list containing the values in ascending order.

    Args:
        values (list): The values to sort. The input list is not modified.

    Returns:
        list: A copy of the values sorted in ascending order.
    """
    sorted_values = values.copy()

    for i in range(len(sorted_values)):
        for j in range(len(sorted_values) - i - 1):
            if sorted_values[j] > sorted_values[j + 1]:
                def bubble_sort(values):
                    """Return a new list containing the given values in ascending order.

                    Args:
                        values (list): The values to sort. The input list is not modified.

                    Returns:
                        list: A copy of the values sorted in ascending order.
                    """
                    sorted_values = values.copy()

                    for i in range(len(sorted_values) - 1):
                        swapped = False

                        for j in range(len(sorted_values) - i - 1):
                            if sorted_values[j] > sorted_values[j + 1]:
                                sorted_values[j], sorted_values[j + 1] = (
                                    sorted_values[j + 1],
                                    sorted_values[j],
                                )
                                swapped = True

                        if not swapped:
                            break

                    return sorted_values

    return sorted_values


    def bubble_sort(values):
        """Return a new list containing the values in ascending order.

        Args:
            values (list): The values to sort. The input list is not modified.

        Returns:
            list: A copy of the values sorted in ascending order.
        """
        sorted_values = values.copy()

        for i in range(len(sorted_values) - 1):
            swapped = False

            for j in range(len(sorted_values) - i - 1):
                if sorted_values[j] > sorted_values[j + 1]:
                    sorted_values[j], sorted_values[j + 1] = (
                        sorted_values[j + 1],
                        sorted_values[j],
                    )
                    swapped = True

            if not swapped:
                break

        return sorted_values


    def sum_of_squares(numbers):
        """Return the sum of the squares of a sequence of numbers.

        Args:
            numbers (Iterable[float | int]): The numbers to square and sum.

        Returns:
            float | int: The sum of all squared numbers.
        """
        return sum(number * number for number in numbers)