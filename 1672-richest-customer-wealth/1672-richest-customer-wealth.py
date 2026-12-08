class Solution(object):
    def maximumWealth(self, accounts):
        """
        :type accounts: List[List[int]]
        :rtype: int
        """
        richest=0
       
        for i in accounts:
            curr=0
            for j in range(len(i)):
                curr+=i[j]
            richest=max(curr,richest)
        return richest