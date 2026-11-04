
def get_min_count(freq):
    min_count = float('inf')

    for count in freq:
        if count != 0:
            min_count = min(min_count, count)

    return min_count


def get_max_count(freq):
    max_count = 0

    for count in freq:
        max_count = max(max_count, count)

    return max_count


def beauty_sum(s):
    total = 0

    for i in range(len(s)):
        freq = [0] * 26

        for j in range(i, len(s)):
            index = ord(s[j]) - ord('a')
            freq[index] += 1

            beauty = get_max_count(freq) - get_min_count(freq)
            total += beauty

    return total


# USER INPUT
s = input("Enter a lowercase string: ")

result = beauty_sum(s)
print("Sum of beauty of all substrings:", result)
