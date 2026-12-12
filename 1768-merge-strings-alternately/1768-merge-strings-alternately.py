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
        if len(word1)==len(word2):
            return ans
        if len(word1)==minlen:
            return ans+word2[minlen:]
        else:
            return ans+word1[minlen:]
