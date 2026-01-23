## step1
- 一つ前に解いた問題[200]の中で幅優先探索してる時に面積をカウントしていけば良さそう
  - カウントを増やすのをどこにしようか悩み中だが直感的には陸続きのポイントを見つけてtraversed_pointsに入れたときの方がわかりやすいはず
  - popする時(処理する時)にカウントしても計算上は問題ないはず(その場合初期値を0にできる良さはある)
  - カウントのさせ方的にpopの時にカウントした方が書きやすかった
  - 追加する際に
- 空の配列は入ってこないことを確認した
- 制約が50*50になっているので後で他の解法も考えてみる

スコープの関係?で下記が動かない
=> step2でChatGPTに聞いて確認したところスコープではなくreturn area_islandとすべきところでNoneを返していた
```py
#
# @lc app=leetcode id=695 lang=python3
#
# [695] Max Area of Island
#

# @lc code=start
class Solution:
    def maxAreaOfIsland(self, grid: list[list[int]]) -> int:
        LAND = 1
        WATER = 0
        num_rows, num_columns = len(grid[0]), len(grid)
        unvisited = set()
        max_area_island = 0

        same_island_direction = ((-1, 0), (1, 0), (0, -1), (0, 1))
        for row in range(num_rows):
            for col in range(num_columns):
                unvisited.add((row, col))

        while unvisited:
            row, col = unvisited.pop()
            if grid[col][row] == WATER:
                continue

            assert grid[col][row] == LAND

            traversed_points = [(row, col)]
            area_island = 1

            while traversed_points:
                row, col = traversed_points.pop()

                def _try_visit(row, col, area_island):
                    if (row, col) not in unvisited:
                        return
                    if row < 0 or num_rows <= row:
                        return
                    if col < 0 or num_columns <= col:
                        return
                    if grid[col][row] == LAND:
                        area_island += 1
                        traversed_points.append((row, col))
                    unvisited.remove((row, col))

                    return area_island

                for diff_row, diff_col in same_island_direction:
                    area_island = _try_visit(
                        row + diff_row, col + diff_col, area_island
                    )

            max_area_island = max(max_area_island, area_island)

        return max_area_island
# @lc code=end
```
スコープが簡単なpopする際にカウントする方法に逃げた
15分ほど掛かった
LANDが"1"ではなく1であることに気づくのに5分掛かったがassertがあったおかげで少し早く気づけた気がする

