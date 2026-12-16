# https://leetcode.com/problems/difference-between-element-sum-and-digit-sum-of-an-array/

class Solution:
    def differenceOfSum(self, nums: list[int]) -> int:
        element_sum = sum(nums)
        digit_sum = 0
        for num in nums:
            while num != 0:
                l = num % 10
                digit_sum += l
                num = num // 10
                
        return abs(element_sum - digit_sum)