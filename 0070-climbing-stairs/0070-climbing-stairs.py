class Solution:
    def climbStairs(self, n: int) -> int:
        ways = {1 : 1,
                2 : 2}
        for i in range(3, n+1):
            ways[i] = ways[i-2] + ways[i-1]
        
        return ways.get(n)