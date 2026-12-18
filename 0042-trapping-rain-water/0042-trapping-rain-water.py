class Solution(object):
    def trap(self, height):
        """
        :type height: List[int]
        :rtype: int
        """
        lmax=[]
        rmax=[]
        trap=[]
        maxi=0
        for i in height:
            maxi=max(maxi,i)
            lmax.append(maxi)
        maxi=0
        for i in range(len(height)-1,-1,-1):
            maxi=max(maxi,height[i])
            rmax.append(maxi)
        rmax.reverse()
        for i in range(len(height)):
            mini=min(lmax[i],rmax[i])
            trap.append(abs(height[i]-mini))
        return sum(trap)