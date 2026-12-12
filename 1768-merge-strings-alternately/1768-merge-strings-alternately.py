class Solution(object):
    def mergeAlternately(self, word1, word2):
        """
        :type word1: str
        :type word2: str
        :rtype: str
        """
        ans=""
        minlen=min(len(word1),len(word2))
        for i in range(minlen):
            ans+=word1[i]
            ans+=word2[i]
        ans+=word1[minlen:]
        ans+=word2[minlen:]
        return ans
