class Solution(object):
    def maxSubArray(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        curr=maxi=nums[0]
        for i in range(1,len(nums)):
            if nums[i]>curr+nums[i]:
                curr=nums[i]
            else:
                curr+=nums[i]
            maxi=max(curr,maxi)
        return maxi