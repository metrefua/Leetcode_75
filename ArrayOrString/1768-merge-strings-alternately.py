class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        result = []
        len_word1 = len(word1)
        len_word2 = len(word2)

        for i in range(min(len_word1, len_word2)):
            result.append(word1[i])
            result.append(word2[i])

        if len_word2 > len_word1:
            result.append(word2[len_word1:len_word2])
        else:
            result.append(word1[len_word2: len_word1])
            
        return "".join(result)
        
        
print(Solution().mergeAlternately("abc", "defgh"))
     