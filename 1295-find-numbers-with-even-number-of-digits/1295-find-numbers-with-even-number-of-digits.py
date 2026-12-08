class Solution(object):
    def findNumbers(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        count=0
        for i in nums:
            len1=0
            while i:
                len1+=1
                i/=10
            if len1%2==0:
                count+=1
        return count