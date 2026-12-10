class Solution(object):
    def characterReplacement(self, s, k):
        """
        :type s: str
        :type k: int
        :rtype: int
        """
        l=0
        d={}
        maxfreq=0
        maxlen=0
        for r in range(len(s)):
            d[s[r]]=d.get(s[r],0)+1
            maxfreq=max(maxfreq,d[s[r]])
            while (r-l+1)-maxfreq > k:
                d[s[l]]-=1
                l+=1

            maxlen=max(maxlen,r-l+1)
        return maxlen