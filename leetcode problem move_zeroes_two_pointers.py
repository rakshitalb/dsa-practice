class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        l = 0
        c = 0

        for r in range(len(nums)):
            if nums[r] != 0:
                nums[l] = nums[r]
                l += 1
            else:
                c += 1

        for i in range(c):
            nums[l] = 0
            l += 1
