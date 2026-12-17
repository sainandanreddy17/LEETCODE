class Solution(object):
    def reversePrefix(self, word, ch):
        """
        :type word: str
        :type ch: str
        :rtype: str
        """
        if word[0]==ch:
            return word
        word.split()
        for i in range(len(word)):
            
            if word[i]==ch:
                return "".join(word[i::-1])+"".join(word[i+1:])
        return word
        