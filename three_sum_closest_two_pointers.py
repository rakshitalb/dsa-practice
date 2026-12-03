class Solution:
    def threeSumClosest(self, nums: list[int], target: int) -> int:
        nums.sort()
        d = float('inf')

        for i in range(len(nums) - 2):
            l = i + 1
            r = len(nums) - 1

            while l < r:
                cs = nums[i] + nums[l] + nums[r]

                if abs(cs - target) < abs(d - target):
                    d = cs

                if cs == target:
                    return cs
                elif cs < target:
                    l += 1
                else:
                    r -= 1

        return d
