class Solution(object):
    def backspaceCompare(self, s, t):
        stac = []
        stack1 = []

        for i in range(len(s)):
            if s[i] == "#":
                if stac:
                    stac.pop()
            else:
                stac.append(s[i])

        for i in range(len(t)):
            if t[i] == "#":
                if stack1:
                    stack1.pop()
            else:
                stack1.append(t[i])

        return stac == stack1