class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        ub = 0
        lb = len(matrix) - 1 if len(matrix) > 1 else 0    # upper-bound and lower-bound for rows
        lc, rc = 0, len(matrix[0]) - 1   # left and right for columns

        # boundary check O(1)
        if matrix[ub][0] > target:
            return False
        if matrix[lb][rc] < target:
            return False
        if matrix[lb][0] < target:
            ub = lb + 1

        # binary search for rows first
        # break when matrix[ub][0]
        while ub <= lb and matrix[ub][0] <= target <= matrix[lb][0]:
            mr = ub + (lb - ub) // 2   # middle row
            if matrix[mr][0] <= target:
                ub = mr + 1
            else:
                lb = mr

        ub -= 1 if ub > 0 else 0
        
        # binary search for columns second
        print(f"search in row {ub}")
        while lc <= rc:
            mc = lc + (rc - lc) // 2  # middle column
            if matrix[ub][mc] == target:
                return True
            elif matrix[ub][mc] < target:
                lc = mc + 1
            else:
                rc = mc - 1
        
        return False