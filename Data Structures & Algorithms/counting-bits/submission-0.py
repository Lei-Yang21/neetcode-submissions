class Solution:
    def countBits(self, n: int) -> List[int]:
        array = []
        def fonction(n):
            res = 0
            for i in range(32):
                if (1 << i) & n:
                    res += 1
            return res
        for i in range(n+1):
            number = fonction(i)
            array.append(number)
        return array
        