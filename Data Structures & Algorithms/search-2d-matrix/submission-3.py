class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        lor, hir = 0, len(matrix) - 1
        loc, hic = 0, len(matrix[0]) - 1

        while lor <= hir:
            midr = (hir - lor) // 2 + lor
            if matrix[midr][0] < target:
                if matrix[midr][-1] < target:
                    lor = midr + 1
                else:
                    break
            elif matrix[midr][0] > target:
                hir = midr - 1
            else:
                return True

        while loc <= hic:
            midc = (hic - loc) // 2 + loc
            if matrix[midr][midc] < target:
                loc = midc + 1
            elif matrix[midr][midc] > target:
                hic = midc - 1
            else:
                return True

        return False