#
# @lc app=leetcode id=200 lang=python3
#
# [200] Number of Islands
#

# @lc code=start
class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        x_grid, y_grid = len(grid[0]), len(grid)
        visited_grid = set()
        search_area = set()
        for u in range(x_grid):
            for v in range(y_grid):
                search_area.add((u, v))
        land_count = 0

        while search_area:
            x, y = search_area.pop()

            if (x, y) in visited_grid:
                continue

            visited_grid.add((x, y))

            if grid[y][x] == "0":
                continue

            land_count += 1
            # print(x, y, grid[y], grid[y][x])
            same_land_points = [(x, y)]
            while same_land_points:
                u, v = same_land_points.pop()
                if u - 1 >= 0:
                    if grid[v][u - 1] == "1" and (u - 1, v) not in visited_grid:
                        same_land_points.append((u - 1, v))
                    visited_grid.add((u - 1, v))
                if u + 1 <= x_grid - 1:
                    if grid[v][u + 1] == "1" and (u + 1, v) not in visited_grid:
                        same_land_points.append((u + 1, v))
                    visited_grid.add((u + 1, v))
                if v - 1 >= 0:
                    if grid[v - 1][u] == "1" and (u, v - 1) not in visited_grid:
                        same_land_points.append((u, v - 1))
                    visited_grid.add((u, v - 1))
                if v + 1 <= y_grid - 1:
                    if grid[v + 1][u] == "1" and (u, v + 1) not in visited_grid:
                        same_land_points.append((u, v + 1))
                    visited_grid.add((u, v + 1))

        return land_count


# @lc code=end
