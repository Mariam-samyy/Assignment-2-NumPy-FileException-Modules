import numpy as np


def read_valid_sales(path):
    valid_sales = []

    try:
        with open(path, "r") as file:
            for line_number, line in enumerate(file, start=1):
                try:
                    value = float(line.strip())

                    if value > 0:
                        valid_sales.append(value)
                    else:
                        print(f"Line {line_number}: Skipped non-positive value: {line.strip()}")

                except ValueError:
                    print(f"Line {line_number}: Skipped invalid value: {line.strip()}")

    except FileNotFoundError:
        print(f"Error: File '{path}' not found.")
        return np.array([], dtype=float)

    return np.array(valid_sales, dtype=float)


def calculate_statistics(values):

    if len(values) == 0:
        return {
            "count": 0,
            "total": 0.0,
            "mean": None,
            "minimum": None,
            "maximum": None
        }

    statistics = {
        "count": len(values),
        "total": np.sum(values),
        "mean": np.mean(values),
        "minimum": np.min(values),
        "maximum": np.max(values)
    }

    return statistics


def save_report(path, statistics):

    try:
        with open(path, "w") as file:
            for key, value in statistics.items():
                file.write(f"{key}: {value}\n")

    except OSError as e:
        print(f"Error saving report: {e}")
        return False

    print(f"Report saved successfully to {path}.")
    return True