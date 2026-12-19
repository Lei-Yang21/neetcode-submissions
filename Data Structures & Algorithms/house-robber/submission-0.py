class Solution:
    def rob(self, nums: List[int]) -> int:
        n = len(nums)
        best = 0 
        current_best =0
        for i in range(n):
            if i >=2:
                best = max(best,nums [i-2])
                nums[i] += best
            current_best = max(current_best,nums[i])
        return current_best 
        