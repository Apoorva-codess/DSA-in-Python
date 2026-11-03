def longest_palindrome(s):
    res = ""
    resLen = 0

    for i in range(len(s)):

        # CASE 1: ODD-LENGTH PALINDROME
        l, r = i, i

        while l >= 0 and r < len(s) and s[l] == s[r]:

            if (r - l + 1) > resLen:
                res = s[l:r + 1]
                resLen = r - l + 1

            l -= 1
            r += 1

        # CASE 2: EVEN-LENGTH PALINDROME
        l, r = i, i + 1

        while l >= 0 and r < len(s) and s[l] == s[r]:

            if (r - l + 1) > resLen:
                res = s[l:r + 1]
                resLen = r - l + 1

            l -= 1
            r += 1

    return res


# USER INPUT
s = input("Enter a string: ")

result = longest_palindrome(s)

print("Longest palindromic substring:", result)
print("Length:", len(result))
