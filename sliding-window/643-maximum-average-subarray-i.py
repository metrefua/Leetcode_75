class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        if len(nums) == 1:
            return float(nums[0])
        left = 0
        right = k
        current_sum = sum(nums[:k])
        max_average = current_sum / k

        while right < len(nums):
            current_sum = current_sum - nums[left] + nums[right]
            max_average = max(max_average, (current_sum)/k)
            left += 1
            right += 1

        return max_average