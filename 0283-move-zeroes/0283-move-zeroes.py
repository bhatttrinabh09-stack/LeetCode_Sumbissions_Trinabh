class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        if(len(nums) == 1 and nums[0] == 0):
            return nums
        
        l = 0
        r = 0

        while r < len(nums):
            if nums[r] != 0:
                nums[l], nums[r] = nums[r], nums[l]
                l += 1

            r += 1

        return nums