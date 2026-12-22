class Solution(object):
    def findDegrees(self, matrix):
        """
        :type matrix: List[List[int]]
        :rtype: List[int]
        """
        ans=[0]*len(matrix)
        for i in range(len(matrix)):
            for j in  matrix[i]:
                if j==1:
                    ans[i]+=1
        return ans
