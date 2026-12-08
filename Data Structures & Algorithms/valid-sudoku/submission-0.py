# Goal: return if a given input matrix of 9x9 is a valid sudoku or not
#
# Valid if all are true: 
# - each row has at most once the digits 1-9
# - each column has at most once the digits 1-9
# - each of the nine 3x3 sub-matrices contain at most the digits 1-9
#
# Initial plan:
# - use a set to keep track of seen items for each row/column/sub-matrix
# - use a hashmap to keep these sets for each particular row/column/sub-matrix
# - check each board position and insert value into correct seen set
# - if value == "." we skip
# - if set is not initialized for a particular row/col/submatrix, initalize it
# - if value is already in one of the seen sets, return False
# - else we add to seen set
# - return True if we have gone through each board position and no violation occured
# - to identify entries in submatrices we can make the coordinates: (row // 3, column // 3) to push each of them into a 3x3 sub_matrix
# - Time: O(r*c)
# - Space: O(r*c)

class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        # seen hashmaps for each row/col/submatrix
        row: dict[int, set[str]] = {}
        column: dict[int, set[str]] = {}
        submatrix: dict[tuple[int,int], set[str]] = {}

        # for each row
        for i in range(9):
            # for each column
            for j in range(9):
                # get the value
                value = board[i][j]

                if value == ".":
                    continue

                # calculate submatrix id that each value belongs to
                submatrix_id = (i // 3, j // 3)

                if i not in row:
                    row[i] = set()
                if j not in column:
                    column[j] = set()
                if submatrix_id not in submatrix:
                    submatrix[submatrix_id] = set()

                if (value in row[i] or
                    value in column[j] or
                    value in submatrix[submatrix_id]
                    ):
                    return False

                row[i].add(value)
                column[j].add(value)
                submatrix[submatrix_id].add(value)

        return True
