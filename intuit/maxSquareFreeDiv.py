"""
Maximum Square-Free Divisor

Your friend gives you a positive integer n. Find the largest positive divisor d of n that is not divisible by any perfect square greater than 1.

Equivalently, d must not be divisible by k^2 for any integer k >= 2. Such a number is called square-free. Return the maximum possible d.

Function
solve(n: long) → long

Examples
Example 1
n = 4
return = 2
The divisors of 4 are 1, 2, and 4. The divisor 4 is divisible by the perfect square 4, while 2 is square-free. Return 2.

Example 2
n = 1
return = 1
The only positive divisor is 1. No perfect square greater than 1 divides it, so return 1.

Example 3
n = 72
return = 6
72 = 2^3 * 3^2. A square-free divisor can use at most one factor of 2 and one factor of 3. Taking both gives the largest valid divisor, 6.

Constraints
1 <= n <= 10^12.
The input and return value use signed 64-bit integers.
"""


class Solution:
    def maxSqFreeDiv(self, n: int) -> int:

        res = 1
        p = 2

        while p*p <= n:

            if (n % p == 0):
                res *= p

                while (n % p == 0):
                    n //= p

            p += 1

        # If somehow the last remaning product is a prime number itself, multiply that to the result
        if n > 1:
            res *= n
            
        return res

s1 = 4
print(Solution().maxSqFreeDiv(s1))

s2 = 1
print(Solution().maxSqFreeDiv(s2))

s3 = 16
print(Solution().maxSqFreeDiv(s3))

s4 = 72
print(Solution().maxSqFreeDiv(s4))