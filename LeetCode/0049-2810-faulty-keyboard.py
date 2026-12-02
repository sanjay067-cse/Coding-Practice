# https://leetcode.com/problems/faulty-keyboard/

class Solution:
    def finalString(self, s: str) -> str:
        t = ""
        for j in range(len(s)):
            if s[j] == 'i':
                t = t[::-1]
            else:
                t += s[j]
        
        return t