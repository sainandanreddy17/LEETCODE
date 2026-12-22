class Solution(object):
    def canFinish(self, numCourses, prerequisites):
        n = numCourses
        indeg = [0] * n
        adj = [[] for i in range(n)]

        for a, b in prerequisites:
            adj[b].append(a)
            indeg[a] += 1

        queue = []
        res = []

        for node in range(n):
            if indeg[node] == 0:
                queue.append(node)

        while queue:
            cur = queue.pop(0)
            res.append(cur)

            for nei in adj[cur]:
                indeg[nei] -= 1

                if indeg[nei] == 0:
                    queue.append(nei)

        return len(res) == n