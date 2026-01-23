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
- step1から変えたい部分
  - 同じ大陸の陸続きを探す時に、該当の位置が陸かどうかを判定させる部分はmethodにした方がいいと思う
    - 上下だけでなく、斜めも含める場合はここのmethodの呼び出し方を変えればOKになる
    - 現在も4回ほぼ同じコードを書いているのでスッキリするはず
    - やっていることは
      - 調査済みであるかどうかの確認
      - 該当のindexがgridの範囲内かどうかの確認
      - 陸であるかどうかの確認
  - step1を見ずに上記をリファクタしたら10分ほど掛かった
  - 元のgridはこの場合変更しない方が良い気がする
  - 変数名はどうか？
    - `search_distinations`は`same_island_distinations`の方がいいか迷った
  - `_add_new_land_point_and_add_visited`に処理をまとめすぎてないか？
    - visitedの判定は外に出してもいいかもだが、関数内で全ての条件を確認してデータの操作をまとめたいと思ったのでひとまとめにした
    - 深さ優先探索を使う場合とどっちがいいか？
      - 特に探索回数は変わらないと思う
      - heapqのライブラリが必要になる
      - 再帰で書けるかもしれない
  - 変数減らせないか？
    - 全体からsearch_areaを引いたらvisitedになっているはずなので、search_areaだけ使って in visitedとしている箇所をnot in search_areaとかけそう
      - そうするとsearch_areaで到達すみかどうかの判定が減らせる(step2-2)
  - 参考程度の値だがmemory 42MB=>34MB　Runtime 310ms=>290msまで減った

- 他の人のコードを見る
- https://github.com/Hiroto-Iizuka/coding_practice/pull/17
  - `x と y は、言語やライブラリによって縦横への対応がバラバラなので、row, col とか、取り違えのないインデックスを使うのが良さそうです。`row,colを思いつかなかったので思いつきたい
  - `LeetCode では、デフォルトで 50,000 となっています。そのため、分岐の順番等の関係で、運よく上限に引っかからなかったのだと思います。再帰関数を実装する際は、再帰回数に気を付けることをおすすめします。`気をつける
- https://github.com/mamo3gr/arai60/pull/16/files
  - `数直線上に一直線に並べたほうが、読み手にとって読みやすくなると思います。`確かに
  - `個人的には「配列が固定長ならtuple, 可変長＝操作する可能性があるならlist」が自然でした。`なるほど
  - `setを使う vs. grid のコピーを作ってそれを使う`これは検討したが、memoに書けていなかった
    - 言語化だ難しいがvisitedをtupleの集合として持っておいた方が,幅優先探索をしているときの頭の使い方と似ている気がしたのでsetを使った(候補から1つだして操作する感じがsetの動作のイメージと重なるのか？)
 - `traverse`横切る/ツリー構造のトラバーサルといった場合には、複雑な経路で連結された複数の要素を順番にたどって情報を取得したり、何らかの操作を行ったりする様子を表す
 - `assert grid[i][j] == self.LAND`わかりやすい
- https://github.com/Yuto729/LeetCode_arai60/pull/22
  - 書きたかったのはdirectionsでdistinationsではなかった。恥ずかしい。
- https://github.com/Kaichi-Irie/leetcode-python/pull/28/files
  - `この return は文法上意味がないため、削除してよいと思います。`毎回省略するか悩んでいた
  - https://google.github.io/styleguide/pyguide.html#doc-function-**returns**
  - `If the function only returns None, this section is not required`


- 他の人のコードを見て修正
  - `x, y` => `row, col`
  - `same_land_points` => `traversed_points`
  - `x < 0 or x >= x_grid` => `x < 0 or x_grid <= x`
  - `x_grid, y_grid` => `num_rows, num_columns`
  - `search_area` => `unvisited` 
  - `_add_new_land_point_and_add_visited` => `_try_visited`
    - https://github.com/Hiroto-Iizuka/coding_practice/pull/17/files#r2715241958
    - 目的や動作に注目したmethod名に変更した
  
## step3
- LAND、WATERは定数にした
- assertがあることによってコメントのような意味合いがあるのに加えて、コメントと異なり実態が乖離することがないのがいいと思いました
- 2回書くので26分掛かっていた
