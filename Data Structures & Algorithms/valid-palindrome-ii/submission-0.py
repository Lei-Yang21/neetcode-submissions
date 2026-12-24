class Solution:
    def validPalindrome(self, s: str) -> bool:
        l, r = 0, len(s) - 1
        while l < r:
            if s[l] != s[r]:
                sans_l = s[:l] + s[l+1:]
                sans_r = s[:r] + s[r+1:]
                return sans_l == sans_l[::-1] or sans_r == sans_r[::-1]
            l += 1
            r -= 1
        return True