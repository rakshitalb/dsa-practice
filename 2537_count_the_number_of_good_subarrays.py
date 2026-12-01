class Solution:
    def countGood(self, nums: list[int], k: int) -> int:
        l = 0
        count = {}
        h = 0
        o = 0

        for r in range(len(nums)):
            h += count.get(nums[r], 0)
            count[nums[r]] = count.get(nums[r], 0) + 1

            while h >= k:
                o += len(nums) - r

                count[nums[l]] -= 1
                h -= count[nums[l]]
                l += 1

        return o
