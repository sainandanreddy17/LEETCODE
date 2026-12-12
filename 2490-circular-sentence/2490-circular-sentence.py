class Solution(object):
    def isCircularSentence(self, sentence):
        """
        :type sentence: str
        :rtype: bool
        """
        
        sentence=sentence.split()
        n=len(sentence)
        for i in range(n):
            if i==n-1:
                if sentence[i][-1]!=sentence[0][0]:
                    return False
            elif sentence[i][-1]!=sentence[i+1][0]:
                return False
        return True
