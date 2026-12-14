class Solution(object):
    def minOperations(self, nums, x):
        target=sum(nums)-x

        if target<0:
            return -1

        l=0
        c=0
        ans=-1

        for r in range(len(nums)):
            c+=nums[r]

            while c>target:
                c-=nums[l]
                l+=1

            if c==target:
                ans=max(ans,r-l+1)

        if ans==-1:
            return -1

        return len(nums)-ans