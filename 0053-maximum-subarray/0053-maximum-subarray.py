class Solution(object):
    def maxSubArray(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        curr=float('-inf')
        sumi=0
        for i in range(len(nums)):
            sumi+=nums[i]
            curr=max(curr,sumi)
            if sumi<0:
                sumi=0
        return curr