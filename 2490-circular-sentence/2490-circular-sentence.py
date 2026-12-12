class Solution(object):
    def isCircularSentence(self, sentence):
        """
        :type sentence: str
        :rtype: bool
        """
        
        
        n=len(sentence)
        if sentence[-1]!=sentence[0]:
            return False
        for i in range(n-1):
            if sentence[i]==" ":
                if sentence[i-1]!=sentence[i+1]:
                    return False
        return True
