class Solution(object):
    def findMaxConsecutiveOnes(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        count=0
        cur=0
        for i in nums:
            if i==1:
                cur+=1
            else:
                if cur>count:
                    count=cur
                cur=0
            if cur>count:
                count=cur
        return count