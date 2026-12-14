class Solution(object):
    def compress(self, chars):
        """
        :type chars: List[str]
        :rtype: int
        """
        i=0
        j=0
        n=len(chars)
        while i<n:
            c=1
            while i+1<n and chars[i]==chars[i+1]:
                c+=1
                i+=1
            chars[j]=chars[i]
            j+=1
            if c>1:
                for k in str(c):
                    chars[j]=k
                    j+=1
            i+=1
        return j