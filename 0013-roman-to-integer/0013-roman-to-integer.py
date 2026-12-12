class Solution(object):
    def romanToInt(self, s):
        """
        :type s: str
        :rtype: int
        """
        d={ 'I' : 1, 'V' : 5, 'X' : 10, 'L' : 50, 'C' : 100, 'D' : 500, 'M' : 1000}
        n=len(s)
        res=0
        for i in range(n-1,-1,-1):
            if i==n-1:
                res+=d[s[i]]
            elif i>=0 and i<n-1:
                if d[s[i]]<d[s[i+1]]:
                    res-=d[s[i]]
                elif d[s[i]]>=d[s[i+1]]:
                    res+=d[s[i]] 
        return res
        