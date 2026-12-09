# https://leetcode.com/problems/number-of-employees-who-met-the-target/

class Solution:
    def numberOfEmployeesWhoMetTarget(self, hours: List[int], target: int) -> int:
        no_of_emp = 0
        for hr in hours:
            if hr >= target:
                no_of_emp += 1
        return no_of_emp