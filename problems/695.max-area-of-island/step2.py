#
# @lc app=leetcode id=695 lang=python3
#
# [695] Max Area of Island
#

# @lc code=start
class UnionFind:
    def __init__(self, row, col):
        self.parent = [[(r, c) for r in range(row)] for c in range(col)]
        self.area = [[0 for _ in range(row)] for _ in range(col)]

    def find(self, points):
        row, col = points
        if self.parent[col][row] == (row, col):
            return points
        return self.find(self.parent[col][row])

    def union(self, x, y):
        x_parent = self.find(x)
        y_parent = self.find(y)

        if x_parent == y_parent:
            return

        x_row, x_col = x_parent
        y_row, y_col = y_parent

        # 下5行いるのか？
        # どっちを親にしてもいい気がするが
        # コメントアウトしてもPassしたが再帰が深くなる場合があるので元々面積が大きい方をrootにする
        if self.area[x_col][x_row] < self.area[y_col][y_row]:
            x_parent, y_parent = y_parent, x_parent
        y_row, y_col = y_parent
        x_row, x_col = x_parent
        self.parent[y_col][y_row] = x_parent
        self.area[x_col][x_row] += self.area[y_col][y_row]


class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        LAND = 1
        WATER = 0

        num_rows, num_columns = len(grid[0]), len(grid)

        uf = UnionFind(num_rows, num_columns)

        # 初期化
        for col in range(num_columns):
            for row in range(num_rows):
                if grid[col][row] == LAND:
                    uf.area[col][row] = 1
        # 左と上はすでに通ってきているはずなので右と下のみでOK
        directions = ((1, 0), (0, 1))

        for col in range(num_columns):
            for row in range(num_rows):
                if grid[col][row] == WATER:
                    continue
                assert grid[col][row] == LAND

                for diff_row, diff_col in directions:
                    if (
                        0 <= row + diff_row < num_rows
                        and 0 <= col + diff_col < num_columns
                    ):
                        if grid[col + diff_col][row + diff_row] == LAND:
                            uf.union((row, col), (row + diff_row, col + diff_col))

        # 集計後の最大値を探しにいく
        max_area_island = 0
        for col in range(num_columns):
            for row in range(num_rows):
                if uf.parent[col][row] == (row, col):
                    max_area_island = max(max_area_island, uf.area[col][row])

        return max_area_island


# @lc code=end
