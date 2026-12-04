class Solution:
    def findPeakGrid(self, mat: List[List[int]]) -> List[int]:
        m = len(mat)
        n = len(mat[0])
        left = 0
        right = n - 1

        while left <= right:
            mid = (left + right) // 2
            row = 0

            for i in range(m):
                if mat[i][mid] > mat[row][mid]:
                    row = i

            if mid > 0 and mat[row][mid-1] > mat[row][mid]:
                right = mid - 1
            elif mid < n-1 and mat[row][mid+1] > mat[row][mid]:
                left = mid + 1
            else:
                return [row, mid]