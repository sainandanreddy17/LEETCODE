class Solution(object):
    def reversePrefix(self, word, ch):
        """
        :type word: str
        :type ch: str
        :rtype: str
        """
        stack=[]
        
        for i in range(len(word)):
            if stack and word[i]==ch:
                stack.append(word[i])
                stack=stack[::-1]
                return "".join(stack)+"".join(word[i+1:])
            else:
                if word[i]==ch:
                    stack.append(word[i])
                    stack=stack[::-1]
                    return "".join(stack)+"".join(word[i+1:])
                else:
                    stack.append(word[i])
        return word