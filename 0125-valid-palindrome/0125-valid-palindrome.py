class Solution(object):
    def isPalindrome(self, s):
        """
        :type s: str
        :rtype: bool
        """
        s=s.lower()
        
        st=""
        for i in s:
            if i.isalnum():
                st+=i
        return st==st[::-1]
