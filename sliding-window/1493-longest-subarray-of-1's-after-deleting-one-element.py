class Solution:
    def longestSubarray(self, nums: list[int]) -> int:
        
        left = 0
        longest = 0
        window_size = 0
        count_zeros = 0

        for num in nums:
            if num == 0:
                count_zeros += 1

            while count_zeros > 1:
                if left < len(nums) and nums[left] == 0:
                    count_zeros -= 1
                window_size -= 1
                left += 1
            window_size += 1
            longest = max(window_size, longest)
            
        return longest - 1