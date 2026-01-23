#
# @lc app=leetcode id=200 lang=python3
#
# [200] Number of Islands
#

# @lc code=start
class Solution:
    def numIslands(self, grid: list[list[str]]) -> int:
        num_rows, num_columns = len(grid[0]), len(grid)
        unvisited = set()
        search_directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
        island_count = 0

        for i in range(num_rows):
            for j in range(num_columns):
                unvisited.add((i, j))

        while unvisited:
            row, col = unvisited.pop()

            if grid[col][row] == "0":
                continue

            island_count += 1
            traversed_points = [(row, col)]

            while traversed_points:
                row, col = traversed_points.pop()

                def _try_visit(row, col):
                    if (row, col) not in unvisited:
                        return
                    if row < 0 or num_rows <= row:
                        return
                    if col < 0 or num_columns <= col:
                        return
                    if grid[col][row] == "1":
                        traversed_points.append((row, col))
                    unvisited.remove((row, col))

                for diff_row, diff_col in search_directions:
                    _try_visit(row + diff_row, col + diff_col)

        return island_count


# @lc code=end
