# https://leetcode.com/problems/find-the-maximum-achievable-number/

class Solution:
    def theMaximumAchievableX(self, num: int, t: int) -> int:
        x = num + 2 * t
        return x