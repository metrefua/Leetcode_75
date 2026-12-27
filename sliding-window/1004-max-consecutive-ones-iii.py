class Solution:
    def longestOnes(self, nums: list[int], k: int) -> int:
        left = 0
        max_ones = 0
        count_zeros = 0
        curr_ones = 0

        for i in range(len(nums)):
            if nums[i] == 0:
                count_zeros += 1
            curr_ones += 1
            while count_zeros > k:
                if left < len(nums) and nums[left] == 0:
                    count_zeros -= 1
                curr_ones -= 1
                left += 1
            max_ones = max(max_ones, curr_ones)

        return max_ones