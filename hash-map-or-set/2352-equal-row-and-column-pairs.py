class Solution:
    def equalPairs(self, grid: list[list[int]]) -> int:
        row = []
        pairs = 0

        for c in range(len(grid)):
            curr_row = []

            for r in range(len(grid)):
                curr_row.append(grid[r][c])
                
            row.append(curr_row)

        for r in row:
            for g in grid:
                if r == g:
                    pairs += 1

        return pairs

