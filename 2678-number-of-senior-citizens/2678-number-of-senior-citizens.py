class Solution(object):
    def countSeniors(self, details):
        """
        :type details: List[str]
        :rtype: int
        """
        cnt=0
        for i in details:
            if int(i[-4:-2])>60:
                cnt+=1
        return cnt