class Solution(object):
    def pivotIndex(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        total=sum(nums)
        lsum=0
       
        for i in range(len(nums)):
            rsum=total-lsum-nums[i]
            if lsum==rsum:
                return i
            lsum+=nums[i]
        return -1