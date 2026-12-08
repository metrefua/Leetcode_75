class Solution:
    def kidsWithCandies(self, candies: list[int], extraCandies: int) -> list[bool]:
        result = []
        max_candies = max(candies)

        for i in range(len(candies)):
            result.append(candies[i] + extraCandies >= max_candies)

        return result
        
        