# https://leetcode.com/problems/first-unique-character-in-a-string/

class Solution:
    def firstUniqChar(self, s: str) -> int:
        count_occ = {}
        for letter in s:
            if letter in count_occ:
                count_occ[letter] += 1
            else:
                count_occ[letter] = 1
        
        k = ""
        for key, value in count_occ.items():
            if value == 1:
                k = key
                break
        
        if k == "":
            return -1
        else:
            return s.index(k)