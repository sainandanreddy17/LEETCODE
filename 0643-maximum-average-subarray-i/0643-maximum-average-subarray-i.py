class Solution(object):
    def findMaxAverage(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: float
        """
        left=0
        res=[]
        total=sum(nums[:k])
        res.append(float(total/float(k)))
        for right in range(k,len(nums)):
            total+=nums[right]
            total-=nums[left]
            left+=1
            res.append(float(total/float(k)))
        return max(res)