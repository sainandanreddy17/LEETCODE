class Solution(object):
    def maxProduct(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
       
        mini=nums[0]
        maxi=nums[0]

        ans=nums[0]

        for i in range(1,len(nums)):
            if  nums[i]<0:
                maxi,mini=mini,maxi
            maxi=max(nums[i],nums[i]*maxi)
            mini=min(nums[i],nums[i]*mini)

            ans=max(ans,maxi)
        return ans
