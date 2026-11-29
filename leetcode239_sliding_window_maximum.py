class Solution:
    def maxSlidingWindow(self, nums: list[int], k: int) -> list[int]:
        l = 0
        result = []

        for r in range(len(nums)):
            while r - l + 1 > k:
                l += 1

            if r - l + 1 == k:
                window = nums[l:r+1]
                window.sort()
                result.append(window[-1])

        return result
