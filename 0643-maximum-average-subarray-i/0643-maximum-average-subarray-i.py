class Solution(object):
    def findMaxAverage(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: float
        """
        left=0
        avg=0
        maxavg=float('-inf')
        total=sum(nums[:k])
        avg=maxavg=float(total/float(k))
        for right in range(k,len(nums)):
            total+=nums[right]
            total-=nums[left]
            left+=1
            avg=(float(total/float(k)))
            if avg>maxavg:
                maxavg=avg
        return maxavg