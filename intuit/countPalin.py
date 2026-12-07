"""
Problem statement
Source note: Updated on 2026-07-17. The original function returned a 32-bit integer, but the input can contain up to 100,000 characters. Because this problem adds the costs of all substrings, a valid total can be larger than 2,147,483,647 and overflow. The return type is now 64-bit so large answers are represented correctly. The judged core task otherwise matches the visible source at about 99%.

A string is called "palindrome-like" if it can be rearranged in any way to become a palindrome. For example, aabb is palindrome-like since it can be rearranged to abba.

For any string, you are allowed to change any number of characters to make it palindrome-like. Let this minimum number of changes be the string's cost.

Given a string s, find the total sum of palindrome transformation costs of all substrings of s.

Function
setTotalPalindromeTransformationCost(s: String) → long
Examples
Example 1
s = "abca"
return = 6
The substrings of "abca" with non-zero cost are "ab", "abc", "abca", "bc", "bca", and "ca". Each costs 1, while single-character substrings cost 0.

The total cost is therefore 6.

Constraints
1 <= n <= 10^5
s consists of lowercase English letters
"""

class Solution:
    def setTotalPalindromeTransformationCost(self, s):

        n = len(s)
        rows = n + 1

        # Walk the string, flip switches + count how many rows each letter is ON in
        switch = [0] * 26  # current ON(1)/OFF(0) for each letter; ON: odd, OFF: even
        on_rows = [0] * 26 # how many rows each letter is ON

        for ch in s:
            switch[ord(ch) - ord("a")] ^= 1
            for letter in range(26):
                on_rows[letter] += switch[letter]

        print("switch: ", switch)
        print("on_rows: ", on_rows)

        # Getting the sum of all the lonely letters
        total_lonely = 0
        for letter in range(26):

            on = on_rows[letter]
            off = rows - on
            total_lonely += on * off

        # But the total lonely numbers also contains the lonely letters that are present in the odd # of rows
        # // 2 rounds down for substrings with an odd number of lonely letters, which are exactly the odd-length substrings, so subtract those.
        # Therefore, we need to count the odd-length substrings
        odd_length = 0
        for L in range(1, n+1, 2):
            odd_length += n - L + 1

        return (total_lonely - odd_length) // 2

s1 = "aabc"
print(Solution().setTotalPalindromeTransformationCost(s1))

s2 = "abca"
print(Solution().setTotalPalindromeTransformationCost(s2))

s3 = "abba"
print(Solution().setTotalPalindromeTransformationCost(s3))
        