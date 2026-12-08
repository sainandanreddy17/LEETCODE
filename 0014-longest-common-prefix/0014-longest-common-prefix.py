class Solution(object):
    def longestCommonPrefix(self, strs):
        """
        :type strs: List[str]
        :rtype: str
        """
        ans=""
        for i in range(len(strs[0])):
            for j in strs:
                if len(j)<=i or j[i]!=strs[0][i]:
                    return ans
            ans+=strs[0][i]
        return ans
        