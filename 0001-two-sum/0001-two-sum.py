class Solution(object):
    def twoSum(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """
        for i in range(len(nums)):
            x=target-nums[i]
            if x in nums[i+1:]:
                nums=nums[i+1:]
                return [i,nums.index(x)+i+1]
            
