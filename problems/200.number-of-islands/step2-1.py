#
# @lc app=leetcode id=200 lang=python3
#
# [200] Number of Islands
#

# @lc code=start
class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        x_grid, y_grid = len(grid[0]), len(grid)
        visited = set()
        search_area = set()
        search_distinations = [(-1, 0), (1, 0), (0, -1), (0, 1)]
        island_count = 0

        for i in range(x_grid):
            for j in range(y_grid):
                search_area.add((i, j))

        while search_area:
            x, y = search_area.pop()

            if (x, y) in visited:
                continue
            visited.add((x, y))

            if grid[y][x] == "0":
                continue

            island_count += 1
            same_land_points = [(x, y)]

            while same_land_points:
                x, y = same_land_points.pop()

                def _add_new_land_point_and_add_visited(x, y):
                    if (x, y) in visited:
                        return
                    if x < 0 or x >= x_grid:
                        return
                    if y < 0 or y >= y_grid:
                        return
                    if grid[y][x] == "1":
                        same_land_points.append((x, y))
                    visited.add((x, y))
                    return

                for dx, dy in search_distinations:
                    _add_new_land_point_and_add_visited(x + dx, y + dy)

        return island_count


# @lc code=end
