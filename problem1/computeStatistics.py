"""Compute statistics (mean, median, mode, variance, std dev) from a data file."""
# pylint: disable=invalid-name

import sys
import time

if len(sys.argv) < 2:
    print("Usage: python computeStatistics.py fileWithData.txt")
    sys.exit(1)

filename = sys.argv[1]

def read_numbers_from_file(filepath):
    """Read numbers from file, handling various formats."""
    numbers = []

    with open(filepath, 'r', encoding='utf-8') as file:
        for line_num, line in enumerate(file, 1):
            line = line.strip()

            if not line:
                continue

            try:
                number = float(line)
                numbers.append(number)
            except ValueError:
                print(f"Warning: Invalid data at line {line_num}: '{line}'")
                continue

    return numbers

def compute_mean(numbers):
    """Compute the mean of the given numbers."""
    if not numbers:
        print("No numbers to compute mean for")
        return None

    return sum(numbers) / len(numbers)

def compute_median(numbers):
    """Compute the median of the given numbers."""
    if not numbers:
        print("No numbers to compute median for")
        return None

    sorted_numbers = sorted(numbers)
    n = len(sorted_numbers)

    if n % 2 == 0:
        mid1 = sorted_numbers[n // 2 - 1]
        mid2 = sorted_numbers[n // 2]
        return (mid1 + mid2) / 2
    return sorted_numbers[n // 2]

def compute_mode(numbers):
    """Compute the mode(s) of the given numbers."""
    if not numbers:
        print("No numbers to compute mode for")
        return None

    # Count frequencies
    frequency = {}
    for num in numbers:
        frequency[num] = frequency.get(num, 0) + 1

    # Find maximum frequency
    max_freq = max(frequency.values())

    # Find all numbers with maximum frequency
    modes = [num for num, freq in frequency.items() if freq == max_freq]

    # If all numbers appear once, there's no mode
    if max_freq == 1:
        return "No mode (all values appear once)"

    # Return single mode or multiple modes
    if len(modes) == 1:
        return modes[0]
    return modes  # Multiple modes

def standard_deviation_and_variance(numbers):
    """Compute sample variance and standard deviation for the given numbers."""
    n = len(numbers)
    if n <= 1:
        return 0.0, 0.0

    mean = sum(numbers) / n
    sum_of_squares = sum((x - mean) ** 2 for x in numbers)
    variance = sum_of_squares / (n - 1)
    return variance, variance ** 0.5

def compute_statistics(numbers):
    """Compute statistics for the given numbers."""
    if not numbers:
        print("No numbers to compute statistics for")
        return None

    mean = compute_mean(numbers)
    median = compute_median(numbers)
    mode = compute_mode(numbers)
    variance, std_deviation = standard_deviation_and_variance(numbers)

    output_lines = [
        f"Mean: {mean}",
        f"Median: {median}",
        f"Mode: {mode}",
        f"Standard deviation: {std_deviation}",
        f"Variance: {variance}"
    ]

    return output_lines


def main():
    """Read numbers from file, compute statistics, and print/write results."""
    start_time = time.time()
    numbers = read_numbers_from_file(filename)
    output_lines = compute_statistics(numbers)
    end_time = time.time()
    elapsed_time = end_time - start_time

    if output_lines is None:
        return None

    # Add elapsed time to output
    output_lines.append(f"Time elapsed: {elapsed_time:.6f} seconds")

    # Print all outputs to screen
    for line in output_lines:
        print(line)

    # Write all outputs to file
    with open("StatisticsResults.txt", "w", encoding='utf-8') as f:
        for line in output_lines:
            f.write(line + "\n")
    return None


if __name__ == "__main__":
    main()
