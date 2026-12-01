class Solution:
    def countSubarrays(self, nums: list[int], k: int) -> int:
        l = 0
        c = 0
        s = 0

        for r in range(len(nums)):
            s += nums[r]

            while s * (r - l + 1) >= k:
                s -= nums[l]
                l += 1

            c += r - l + 1

        return c
