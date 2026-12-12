# https://leetcode.com/problems/find-if-digit-game-can-be-won/

class Solution:
    def canAliceWin(self, nums: List[int]) -> bool:
        sum1, sum2 = 0, 0
        for num in nums:
            if num <= 9:
                sum1 += num
            else:
                sum2 += num
                
        return sum1 != sum2