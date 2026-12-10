class Solution(object):
    def maxProduct(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        if len(nums)==1:
            return nums[0]
        minpro=nums[0]
        maxpro=nums[0]

        ans=nums[0]

        for i in range(1,len(nums)):
            if  nums[i]<0:
                maxpro,minpro=minpro,maxpro
            maxpro=max(nums[i],nums[i]*maxpro)
            minpro=min(nums[i],nums[i]*minpro)

            ans=max(ans,maxpro)
        return ans
