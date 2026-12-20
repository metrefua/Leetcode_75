class Solution:
    def maxVowels(self, s: str, k: int) -> int:
        vowel = {"a","i","o","e","u"}
        left = 0
        right = k
        max_vowel = 0
        count = 0
        for char in s[0:k]:
            if char in vowel:
                count += 1
        max_vowel = max(count, max_vowel)
        
        while right < len(s):
            if s[left] in vowel:
                count -= 1
            if s[right] in vowel:
                count += 1
            max_vowel = max(count, max_vowel)
            left += 1
            right += 1

        return max_vowel