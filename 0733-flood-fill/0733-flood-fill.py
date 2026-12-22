class Solution(object):
    def floodFill(self, image, sr, sc, color):
        m=len(image)
        n=len(image[0])
        og=image[sr][sc]
        if og==color:
            return image
        def dfs(i,j):
            if i<0 or j<0 or i>=m or j>=n:
                return 
            if image[i][j]!=og:
                return 
            image[i][j]=color
            dfs(i-1,j)
            dfs(i+1,j)
            dfs(i,j-1)
            dfs(i,j+1)
        dfs(sr,sc)
        return image