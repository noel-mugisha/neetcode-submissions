class Solution:
    def canJump(self, nums: List[int]) -> bool:
        l = r = 0

        while l < len(nums):
            if l > r:
                return False

            r = max(r, nums[l] + l)
            l += 1

        return True        