class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        left = 0
        right = len(matrix)

        cols = len(matrix[0])

        while left < right:
            mid = left + (right - left) // 2

            if target <= matrix[mid][cols - 1]:
                right = mid
            else:
                left = mid + 1

        if left >= len(matrix):
            return False

        row = matrix[left]
        if not(row[0] <= target <= row[cols -1]):
            return False

        left = 0
        right = cols

        while left < right:
            mid = left + (right - left) // 2
            if target <= row[mid]:
                right = mid
            else:
                left = mid + 1

        return left <= cols - 1 and row[left] == target
        