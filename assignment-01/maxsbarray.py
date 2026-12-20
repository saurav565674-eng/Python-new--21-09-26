class Solution(object):
    def maxSubArray(self, nums):
            
        curr = best = nums[0]
        for x in nums[1:]:
            curr = x if x > curr + x else curr + x
            if curr > best:
                best = curr
        return best
