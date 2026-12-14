class Solution(object):
    def equalSubstring(self, s, t, maxCost):
        cost=[]
        for i in range(len(s)):
            cost.append(abs(ord(s[i])-ord(t[i])))

        c=0
        left=0
        ans=0

        for i in range(len(cost)):
            c+=cost[i]

            while c>maxCost:
                c-=cost[left]
                left+=1

            ans=max(ans,i-left+1)

        return ans