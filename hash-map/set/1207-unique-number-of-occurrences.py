from collections import Counter

class Solution:
    def uniqueOccurrences(self, arr: list[int]) -> bool:
        count = Counter(arr)
        
        unique = []
        for frequency in count.values():
            if frequency in unique:
                return False
            else:
                unique.append(frequency)
        return True