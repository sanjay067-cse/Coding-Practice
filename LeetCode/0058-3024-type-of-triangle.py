# https://leetcode.com/problems/type-of-triangle/

class Solution:
    def triangleType(self, nums: List[int]) -> str:
        if nums[0] + nums[1] > nums[2] and nums[0] + nums[2] > nums[1] and nums[1] + nums[2] > nums[0]:
            tri_type = set(nums)
            if len(tri_type) == 1:
                return "equilateral"
            elif len(tri_type) == 2:
                return "isosceles"
            else:
                return "scalene"
        
        else:
            return "none"     