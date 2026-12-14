# https://leetcode.com/problems/count-the-digits-that-divide-a-number/

class Solution:
    def countDigits(self, num: int) -> int:
        count = 0
        n = num
        while n != 0:
            l_digit = n % 10
            if num % l_digit == 0:
                count += 1

            n = n // 10

        return count