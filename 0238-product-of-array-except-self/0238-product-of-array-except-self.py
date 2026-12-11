class Solution(object):
    def productExceptSelf(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        prefix=1
        suffix=1
        n=len(nums)
        ans=[1]*n
        ans[0]=nums[0]
        
        for i in range(1,n+1):
            ans[i-1]=prefix
            prefix*=nums[i-1]
        print(ans)
        
        for i in range(n-1,-1,-1):
            ans[i]*=suffix
            suffix*=nums[i]
        print(ans)
        return ans