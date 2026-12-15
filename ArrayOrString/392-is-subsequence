class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        i = 0
        
        for char_t in t:
            if i < len(s) and char_t == s[i]:
                i += 1

        return len(s) == i
                
        