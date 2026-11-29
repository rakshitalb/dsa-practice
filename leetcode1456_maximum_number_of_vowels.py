class Solution:
    def maxVowels(self, s: str, k: int) -> int:
        v = "aeiouAEIOU"
        l = 0
        m = 0
        vv = 0

        for r in range(len(s)):
            if s[r] in v:
                vv += 1

            while r - l + 1 > k:
                if s[l] in v:
                    vv -= 1
                l += 1

            if r - l + 1 == k:
                m = max(m, vv)

        return m
