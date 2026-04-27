#1. Sort Characters by Frequency

def frequency_sort(s):
    from collections import Counter

    # Count the frequency of each character in the string
    char_count = Counter(s)

    # Sort characters by frequency in descending order
    sorted_chars = sorted(char_count.items(), key=lambda item: item[1], reverse=True)

    # Build the result string based on sorted characters and their frequencies
    result = []
    for char, freq in sorted_chars:
        result.append(char * freq)  # Append the character multiplied by its frequency

    return ''.join(result)  # Join the list into a string and return