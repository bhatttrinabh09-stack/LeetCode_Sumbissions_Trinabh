class Solution:
    def thirdMax(self, nums: list[int]) -> int:
        nums_set = sorted(list(set(nums)))
        if len(nums_set) < 3:
            return max(nums_set)
        else:
            return nums_set[-3]