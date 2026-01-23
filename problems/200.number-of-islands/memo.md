## step1
- 調査済みかどうかの二次元配列を用意して、i,jの順に小さい方を見ていき調査する点がなくなれば終わる
- indexが小さい方から確認していき、1を見つけたら左と右と下を確認していってどこまで同じlandか確認する
- 確認するときは幅優先探索でも深さ優先でもどっちでも変わらなさそう
- 時間計算量はO(mn),空間計算量もO(mn)
- m.nが1以上なので空の配列が与えられることはなし

- 20分ほどで回答が書けたが、バグが取れない
```py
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
            while len(same_land_points):
                u, v = same_land_points.pop()
                if u - 1 >= 0:
                    if grid[v][u - 1] == "1" and (u - 1, v) in visited_grid:
                        same_land_points.append((u - 1, v))
                    visited_grid.add((u - 1, v))
                if u + 1 <= x_grid - 1:
                    if grid[v][u + 1] == "1" and (u + 1, v) in visited_grid:
                        same_land_points.append((u + 1, v))
                    visited_grid.add((u + 1, v))
                if v - 1 >= 0:
                    if grid[v - 1][u] == "1" and (u, v - 1) in visited_grid:
                        same_land_points.append((u, v - 1))
                    visited_grid.add((u, v - 1))
                if v + 1 <= y_grid - 1:
                    if grid[v + 1][u] == "1" and (u, v + 1) in visited_grid:
                        same_land_points.append((u, v + 1))
                    visited_grid.add((u, v + 1))

        return land_count

```
- `if grid[v][u - 1] == "1" and (u - 1, v) in visited_grid:`などで`not in` とすべきところをinと書いていた
  - 見つけるまでに20分以上かかっている。。。
  - 幅優先探索で解いた
  - 実装の遅さとバグとりの遅さがとても課題に感じる 
  - 元々gridが与えられていない場合は周囲を"0"で囲む番兵?的なやつを使うと楽になるかもしれないと思ったがいい方法は思いつかなかった

## step2

## step3

