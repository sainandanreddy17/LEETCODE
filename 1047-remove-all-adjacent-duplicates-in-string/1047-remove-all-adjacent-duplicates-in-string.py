class Solution(object):
    def removeDuplicates(self, s):
        """
        :type s: str
        :rtype: str
        """
        stack=[]
        top=""
        for i in s:
            if len(stack)==0:
                stack.append(i)
                top=i
            else:
                if i==top:
                    stack.pop()
                    if len(stack)==0:
                        top=""
                    else:
                        top=stack[-1]
                else:
                    stack.append(i)
                    top=i
        return "".join(stack)