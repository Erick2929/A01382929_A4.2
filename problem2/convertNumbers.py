"""Convert numbers to binary and hexadecimal representations."""
# pylint: disable=invalid-name

import sys
import time

if len(sys.argv) < 2:
    print("Usage: python convertNumbers.py fileWithData.txt")
    sys.exit(1)

filename = sys.argv[1]


def read_numbers_from_file(filepath):
    """Read integer numbers from file, handling invalid data."""
    numbers = []

    with open(filepath, 'r', encoding='utf-8') as file:
        for line_num, line in enumerate(file, 1):
            line = line.strip()

            if not line:
                continue

            try:
                number = int(line)
                numbers.append(number)
            except ValueError:
                print(f"Warning: Invalid data at line {line_num}: '{line}'")
                continue

    return numbers


def convert_to_binary(num):
    """Convert a decimal number to binary."""
    if num == 0:
        return "0"

    if num < 0:
        sign = "-"
        num = abs(num)
    else:
        sign = ""

    binary = ""
    while num > 0:
        binary = str(num % 2) + binary
        num = num // 2

    return sign + binary


def convert_to_hexadecimal(num):
    """Convert a decimal number to hexadecimal."""
    if num == 0:
        return "0"

    if num < 0:
        sign = "-"
        num = abs(num)
    else:
        sign = ""

    hex_chars = "0123456789ABCDEF"
    hexadecimal = ""

    while num > 0:
        hexadecimal = hex_chars[num % 16] + hexadecimal
        num = num // 16

    return sign + hexadecimal


def convert_numbers(numbers):
    """Convert all numbers to binary and hexadecimal."""
    if not numbers:
        print("No numbers to convert")
        return None

    output_lines = []

    for num in numbers:
        binary = convert_to_binary(num)
        hexadecimal = convert_to_hexadecimal(num)
        output_lines.append(f"{num} -> Binary: {binary}, Hexadecimal: {hexadecimal}")

    return output_lines


def main():
    """Read numbers from file, convert them, and print/write results."""
    start_time = time.time()
    numbers = read_numbers_from_file(filename)
    output_lines = convert_numbers(numbers)
    end_time = time.time()
    elapsed_time = end_time - start_time

    if output_lines is None:
        print(f"Time elapsed: {elapsed_time:.6f} seconds")
        return None

    # Add elapsed time to output
    output_lines.append(f"Time elapsed: {elapsed_time:.6f} seconds")

    # Print all outputs to screen
    for line in output_lines:
        print(line)

    # Write all outputs to file
    with open("ConvertionResults.txt", "w", encoding='utf-8') as f:
        for line in output_lines:
            f.write(line + "\n")

    return None


if __name__ == "__main__":
    main()
