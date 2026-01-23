#
# @lc app=leetcode id=200 lang=python3
#
# [200] Number of Islands
#

# @lc code=start
class Solution:
    def numIslands(self, grid: list[list[str]]) -> int:
        LAND = "1"
        WATER = "0"
        num_rows, num_columns = len(grid[0]), len(grid)
        num_island = 0
        same_island_directions = ((-1, 0), (1, 0), (0, -1), (0, 1))
        unvisited = set()
        [unvisited.add((i, j)) for i in range(num_rows) for j in range(num_columns)]

        while unvisited:
            row, col = unvisited.pop()

            if grid[col][row] == WATER:
                continue

            assert grid[col][row] == LAND
            num_island += 1

            traversed_points = [(row, col)]

            while traversed_points:
                row, col = traversed_points.pop()

                def _try_visit(row, col):
                    if (row, col) not in unvisited:
                        return
                    if row < 0 and num_rows <= row:
                        return
                    if col < 0 and num_columns <= col:
                        return
                    if grid[col][row] == LAND:
                        traversed_points.append((row, col))
                    unvisited.remove((row, col))

                for diff_row, diff_col in same_island_directions:
                    _try_visit(row + diff_row, col + diff_col)

        return num_island


# @lc code=end
