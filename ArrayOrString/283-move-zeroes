class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        left = 0
        count = 0
        right = len(nums) -1

        for i in range(len(nums)):
            if nums[i] != 0:
                nums[left] = nums[i]
                left += 1
            else: 
                count += 1
        for _ in range(count):
            nums[right] = 0
            right -= 1
        return nums   

        