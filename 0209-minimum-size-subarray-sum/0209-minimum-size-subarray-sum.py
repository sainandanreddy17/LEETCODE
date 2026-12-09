class Solution(object):
    def minSubArrayLen(self, target, nums):
        """
        :type target: int
        :type nums: List[int]
        :rtype: int
        """
        left=0
        s=0
        minlen=float('inf')
        for right in range(len(nums)):
            s+=nums[right]
            while s>=target:
                length=right-left+1
                minlen=min(length,minlen)
                s-=nums[left]
                left+=1
        if minlen==float('inf'):
            return 0
        else:
            return minlen