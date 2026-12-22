class Solution(object):
    def findDegrees(self, matrix):
        """
        :type matrix: List[List[int]]
        :rtype: List[int]
        """
        ans=[0]*len(matrix)
        i=0
        for j in  matrix:
            ans[i]+=j.count(1)
            i+=1
        return ans
