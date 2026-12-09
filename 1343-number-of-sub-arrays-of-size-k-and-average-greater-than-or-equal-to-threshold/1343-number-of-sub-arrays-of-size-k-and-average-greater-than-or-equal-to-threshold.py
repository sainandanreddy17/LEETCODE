class Solution(object):
    def numOfSubarrays(self, arr, k, threshold):
        """
        :type arr: List[int]
        :type k: int
        :type threshold: int
        :rtype: int
        """
        left=0
        cnt=0
        sum1=sum(arr[:k])
        avg=float(sum1/float(k))
        if avg>=threshold:
            cnt+=1
        for right in range(k,len(arr)):
            sum1+=arr[right]
            sum1-=arr[left]
            avg=float(sum1/float(k))
            if avg>=threshold:
                cnt+=1
            left+=1
        return cnt