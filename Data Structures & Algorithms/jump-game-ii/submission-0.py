class Solution:
    def jump(self, nums: List[int]) -> int:
        min_jumps = 0
        l = r = 0

        while r < len(nums) - 1:
            farthest = l

            for i in range(l, r + 1):
                farthest = max(farthest, nums[i] + i)
            
            min_jumps += 1
            l = r + 1
            r = farthest
        
        return min_jumps
        