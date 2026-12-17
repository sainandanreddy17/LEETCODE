class Solution(object):
    def nextGreaterElement(self, nums1, nums2):
        """
        :type nums1: List[int]
        :type nums2: List[int]
        :rtype: List[int]
        """
        d={}
        stack=[]
        ans=[]
        for i in nums2:
            while stack and i>stack[-1]:
                d[stack[-1]]=d.get(stack[-1],0)+i
                stack.pop()
                
            stack.append(i) 

        while stack:
            d[stack[-1]]=d.get(stack[-1],0)-1
            stack.pop()
        for i in nums1:
            ans.append(d[i])
        return ans