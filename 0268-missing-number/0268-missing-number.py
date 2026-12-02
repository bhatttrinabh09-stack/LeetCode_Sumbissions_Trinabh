class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        n1 = set(nums)
        n2 = set(range(len(nums)+1))
        diff = n2 - n1
        return diff.pop()