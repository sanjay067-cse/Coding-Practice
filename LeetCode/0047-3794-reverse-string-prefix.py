# https://leetcode.com/problems/reverse-string-prefix/

class Solution:
    def reversePrefix(self, s: str, k: int) -> str:
        rev = ""
        j = k - 1
        while j >= 0:
            rev += s[j]
            j -= 1
        
        rev += s[k: ]
        return rev