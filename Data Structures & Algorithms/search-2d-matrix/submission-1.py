# Goal: search a matrix for a target, return true/false
# Info: each row is sorted non-decreasing 
#
# Questions:
# - input validation needed?
# - size of matrix: m x n
#
# Initial plan:
# - iterate through each row, perform binary search on each row
# - early return if found (true)
# - Time: O(log(n*m))
# - Space: O(1)

class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        # iterate through each matrix row
        for n in range(len(matrix)):
            # binary search
            left = 0
            right = len(matrix[n]) - 1

            while (left < right):
                middle = (left + right) // 2

                if (matrix[n][middle] == target):
                    return True

                elif (target < matrix[n][middle]):
                    right = middle -1

                else:
                    left = middle + 1

        return False
        