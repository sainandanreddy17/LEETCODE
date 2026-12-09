class Solution(object):
    def longestOnes(self, nums, k):
        left = 0
        count0 = 0
        maxcount1 = 0

        for right in range(len(nums)):
            if nums[right] == 0:
                count0 += 1

            while count0 > k:
                if nums[left] == 0:
                    count0 -= 1
                left += 1

            maxcount1 = max(maxcount1, right - left + 1)

        return maxcount1