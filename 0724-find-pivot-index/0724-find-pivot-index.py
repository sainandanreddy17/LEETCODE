class Solution(object):
    def pivotIndex(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        total=sum(nums)
        for i in range(len(nums)):
            if i<=len(nums)//2:
                lsum=sum(nums[:i])
                rsum=total-lsum-nums[i]
            else:
                rsum=sum(nums[i+1:])
                lsum=total-rsum-nums[i]
            if lsum==rsum:
                return i
        return -1