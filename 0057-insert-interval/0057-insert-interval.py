class Solution(object):
    def insert(self, intervals, newInterval):
        """
        :type intervals: List[List[int]]
        :type newInterval: List[int]
        :rtype: List[List[int]]
        """
        intervals.append(newInterval)
        intervals.sort()
        start=intervals[0][0]
        end=intervals[0][1]
        res=[]
        n=len(intervals)
        for i in range(1,n):
            if end>=intervals[i][0]:
                end=max(end,intervals[i][1])
            else:
                res.append([start,end])
                start=intervals[i][0]
                end=intervals[i][1]
        res.append([start,end])
        return res