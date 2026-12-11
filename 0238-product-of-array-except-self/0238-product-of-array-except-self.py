class Solution(object):
    def productExceptSelf(self, nums):
        prefix = 1
        suffix = 1
        n = len(nums)
        ans = [1]*n

        for i in range(1, n+1):
            ans[i-1] = prefix
            prefix *= nums[i-1]

        for i in range(n-1, -1, -1):
            ans[i] *= suffix
            suffix *= nums[i]

        return ans