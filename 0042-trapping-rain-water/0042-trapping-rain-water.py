class Solution:
    def trap(self, height):
        st=[]
        ans=0
        for i in range(len(height)):
            while st and height[i] > height[st[-1]]:
                curr=height[st.pop()]
                if not st:
                    break
                
                width=i-st[-1]-1
                h=min(height[st[-1]],height[i])-curr
                ans+=h*width
            st.append(i)
        return ans