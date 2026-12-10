class Solution(object):
    def arrayChange(self, nums, operations):
        """
        :type nums: List[int]
        :type operations: List[List[int]]
        :rtype: List[int]
        """
        d={}
        for i in range(len(nums)):
            d[nums[i]]=i

        for i in range(len(operations)):
            nums[d[operations[i][0]]]=operations[i][1]
            d[operations[i][1]]=d[operations[i][0]]
        return nums