from collections import deque

class Solution:
    def continuousSubarrays(self, nums: List[int]) -> int:
        l = 0
        c = 0
        mx = deque()
        mn = deque()

        for r in range(len(nums)):

            while mx and nums[mx[-1]] < nums[r]:
                mx.pop()
            mx.append(r)

            while mn and nums[mn[-1]] > nums[r]:
                mn.pop()
            mn.append(r)

            while nums[mx[0]] - nums[mn[0]] > 2:
                l += 1

                if mx[0] < l:
                    mx.popleft()

                if mn[0] < l:
                    mn.popleft()

            c += r - l + 1

        return c
        
