"""Count word frequencies in a text file."""
# pylint: disable=invalid-name

import sys
import time

if len(sys.argv) < 2:
    print("Usage: python wordCount.py fileWithData.txt")
    sys.exit(1)

filename = sys.argv[1]


def read_words_from_file(filepath):
    """Read words from file, handling invalid data."""
    words = []

    try:
        with open(filepath, 'r', encoding='utf-8') as file:
            for line in file:
                line = line.strip()

                if not line:
                    continue

                # Split line into words (by whitespace)
                line_words = line.split()

                # Clean and validate each word
                for word in line_words:
                    # Remove common punctuation and convert to lowercase
                    cleaned_word = word.lower().strip('.,;:!?"()[]{}')

                    if cleaned_word:
                        words.append(cleaned_word)

    except FileNotFoundError:
        print(f"Error: File '{filepath}' not found")
        return None
    except (OSError, UnicodeDecodeError) as e:
        print(f"Error reading file: {e}")
        return None

    return words


def count_word_frequencies(words):
    """Count frequency of each distinct word (custom algorithm)."""
    if not words:
        print("No words to count")
        return None

    # Manual frequency counting (no Counter from collections)
    frequency = {}

    for word in words:
        if word in frequency:
            frequency[word] += 1
        else:
            frequency[word] = 1

    return frequency


def format_results(frequency):
    """Format word frequency results for output."""
    if not frequency:
        return None

    output_lines = []

    # Sort by frequency (descending), then alphabetically
    sorted_items = sorted(frequency.items(), key=lambda x: (-x[1], x[0]))

    output_lines.append(f"Total distinct words: {len(frequency)}")
    output_lines.append(f"Total words: {sum(frequency.values())}")
    output_lines.append("")
    output_lines.append("Word frequencies:")
    output_lines.append("-" * 40)

    for word, count in sorted_items:
        output_lines.append(f"{word}: {count}")

    return output_lines


def main():
    """Read words from file, count frequencies, and print/write results."""
    start_time = time.time()

    words = read_words_from_file(filename)

    if words is None:
        end_time = time.time()
        elapsed_time = end_time - start_time
        print(f"Time elapsed: {elapsed_time:.6f} seconds")
        return None

    frequency = count_word_frequencies(words)

    if frequency is None:
        end_time = time.time()
        elapsed_time = end_time - start_time
        print(f"Time elapsed: {elapsed_time:.6f} seconds")
        return None

    output_lines = format_results(frequency)
    end_time = time.time()
    elapsed_time = end_time - start_time

    if output_lines is None:
        print(f"Time elapsed: {elapsed_time:.6f} seconds")
        return None

    # Add elapsed time to output
    output_lines.append("-" * 40)
    output_lines.append(f"Time elapsed: {elapsed_time:.6f} seconds")

    # Print all outputs to screen
    for line in output_lines:
        print(line)

    # Write all outputs to file
    with open("WordCountResults.txt", "w", encoding='utf-8') as f:
        for line in output_lines:
            f.write(line + "\n")

    return None


if __name__ == "__main__":
    main()
