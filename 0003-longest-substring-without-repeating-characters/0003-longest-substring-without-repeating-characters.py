class Solution(object):
    def lengthOfLongestSubstring(self, s):
        left = 0
        l=[]
        maxlen=0

        for right in range(len(s)):
            while s[right] in l:
                l.remove(s[left])
                left+=1
            l.append(s[right])
            length=right-left+1
            maxlen=max(maxlen,length)

        return maxlen