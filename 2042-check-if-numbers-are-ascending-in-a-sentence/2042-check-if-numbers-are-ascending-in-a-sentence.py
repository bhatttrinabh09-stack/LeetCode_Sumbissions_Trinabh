class Solution:
    def areNumbersAscending(self, s: str) -> bool:
        tokens = s.split()
        nums = []
        for t in tokens:
            if t.isnumeric():
                nums.append(int(t))

        return all(nums[i] < nums[i + 1] for i in range(len(nums) - 1))