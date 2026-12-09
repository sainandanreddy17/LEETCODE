class Solution(object):
    def findMaxAverage(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: float
        """
        left=0
        s=sum(nums[:k])
        maxsum=s
        for right in range(k,len(nums)):
            s+=nums[right]
            s-=nums[left]
            left+=1
            maxsum=max(s,maxsum)
        return maxsum/float(k)