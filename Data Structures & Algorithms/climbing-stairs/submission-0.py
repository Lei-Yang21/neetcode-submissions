class Solution:
    def climbStairs(self, n: int) -> int:
        if n < 3:
            return n
        one = 1
        two = 2
        for i in range(n-2):
            two,one= one+two,two
        return two
        