class Solution(object):
    def maxSubarraySumCircular(self, nums):
        total = sum(nums)

        maxsum = nums[0]
        minsum = nums[0]

        currmax = 0
        currmin = 0

        for num in nums:
            currmax = max(num, currmax + num)
            maxsum = max(maxsum, currmax)

            currmin = min(num, currmin + num)
            minsum = min(minsum, currmin)

        if maxsum < 0:
            return maxsum

        return max(maxsum, total - minsum)