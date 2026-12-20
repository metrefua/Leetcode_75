class Solution:
    def maxOperations(self, nums: List[int], k: int) -> int:
        seen = {}
        operations = 0

        for num in nums:
            difference = k - num
            if difference in seen:
                operations += 1
                if seen[difference] == 1:
                    seen.pop(difference)
                else:
                    seen[difference] -= 1
            else:
                if num in seen:
                    seen[num] += 1
                else:
                    seen[num] = 1
                

        return operations