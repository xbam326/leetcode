#
# @lc app=leetcode id=695 lang=python3
#
# [695] Max Area of Island
#

# @lc code=start
LAND = 1
WATER = 0


class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        num_rows, num_columns = len(grid[0]), len(grid)
        unvisited = set()
        max_area_island = 0

        same_island_directions = ((-1, 0), (1, 0), (0, -1), (0, 1))

        for row in range(num_rows):
            for col in range(num_columns):
                unvisited.add((row, col))

        while unvisited:
            row, col = unvisited.pop()

            if grid[col][row] == WATER:
                continue

            assert grid[col][row] == LAND
            traversed_points = [(row, col)]
            area_island = 0

            while traversed_points:
                row, col = traversed_points.pop()
                area_island += 1

                def _try_visit(row, col):
                    if (row, col) not in unvisited:
                        return
                    if row < 0 or num_rows <= row:
                        return
                    if col < 0 or num_columns <= col:
                        return
                    if grid[col][row] == LAND:
                        traversed_points.append((row, col))
                    unvisited.remove((row, col))

                for diff_row, diff_col in same_island_directions:
                    _try_visit(row + diff_row, col + diff_col)

            max_area_island = max(area_island, max_area_island)

        return max_area_island


# @lc code=end
