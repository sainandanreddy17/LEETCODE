class Solution(object):
    def rotateString(self, s, goal):
        """
        :type s: str
        :type goal: str
        :rtype: bool
        """
        if len(s)!=len(goal):
            return False
        for k in range(len(s)):
            if s[k:]+s[:k] == goal:
                return True
        return False
