class Solution(object):
    def pivotIndex(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        total=sum(nums)
        for i in range(len(nums)):
            lsum=sum(nums[:i])
            rsum=total-lsum-nums[i]
            if lsum==rsum:
                return i
        return -1