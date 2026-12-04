import math


def calculate(numbers):
    if len(numbers) != 9:
        raise ValueError("List must contain nine numbers.")

    rows = [numbers[index:index + 3] for index in range(0, 9, 3)]
    columns = [[row[index] for row in rows] for index in range(3)]
    groups = (columns, rows, [numbers])

    def calculate_statistic(group, statistic):
        if statistic == "mean":
            return sum(group) / len(group)
        if statistic == "variance":
            average = sum(group) / len(group)
            return sum((value - average) ** 2 for value in group) / len(group)
        if statistic == "standard deviation":
            average = sum(group) / len(group)
            variance = sum((value - average) ** 2 for value in group) / len(group)
            return math.sqrt(variance)
        if statistic == "max":
            return max(group)
        if statistic == "min":
            return min(group)
        return sum(group)

    calculations = {
        statistic: [
            [calculate_statistic(group, statistic) for group in axis_groups]
            for axis_groups in groups
        ]
        for statistic in ("mean", "variance", "standard deviation", "max", "min", "sum")
    }

    return calculations