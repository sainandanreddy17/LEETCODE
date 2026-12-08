class Solution(object):
    def searchMatrix(self, matrix, target):
        r = len(matrix)
        c = len(matrix[0])
        l = 0
        h = r * c - 1

        while l <= h:
            mid = (l + h) // 2

            i = mid // c
            j = mid % c

            if matrix[i][j] == target:
                return True
            elif matrix[i][j] < target:
                l = mid + 1
            else:
                h = mid - 1

        return False