class Solution(object):
    def plusOne(self, digits):
        """
        :type digits: List[int]
        :rtype: List[int]
        """
        s=""
        for i in digits:
            s+=str(i)

        s=int(s)
        s+=1
        s=str(s)
        arr=[]
        for i in s:
            arr.append(int(i))
        return arr

