class Solution:
    def pivotIndex(self, nums: list[int]) -> int:
        left_sum = 0
        right_sum = sum(nums) - nums[0]

        if left_sum == right_sum:
            return 0
        else: 
            for i in range(1,len(nums)):
                left_sum += nums[i-1]
                right_sum -= nums[i]
                if left_sum == right_sum:
                    return i

        return -1