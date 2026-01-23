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

## step2
- スコープの理解が浅いことが課題
  - 引数に入れて返り値を貰い更新する方針で問題なかった
  - nonlocalを使う方法もあるがどうか？
    - 無闇に使うのは良くないが今回はむしろ取り回しがなくなりわかりやすくなりそうだと個人的には思う
- 他の解法はないかどうか
  - 思いつかない
- 他の人のコードを読む
- https://github.com/mamo3gr/arai60/pull/18/files
  - 先生はpopした時にカウントしている
  - `一方で、返り値のあるメソッドに副作用があるのはコマンドクエリ分離の観点から好ましくないと感じるので今のままでもいい気がします。` コマンドクエリ分離をDDDみたいなもっと大きいくくりの設計の話だと思っていたのでmethod単位でも有効なのは知らなかったし意識できていなかった。Query  → 副作用なし・returnあり,Command → 副作用あり・returnなし
  - https://github.com/mamo3gr/arai60/pull/18/files#r2658653738
  - 一連のやり取りは結構難しく感じた
  - UnionFindはまだどんなアルゴリズムなのか勉強したことがないので勉強しておきたい
  - memoを見てぼんやり理解はした
- https://github.com/Yuto729/LeetCode_arai60/pull/23/files
  - 自分ではunvisitedとしているところはfrontierでも良いと思った
- https://github.com/Shoichifunyu/shofun/pull/13/files
- https://github.com/yas-2023/leetcode_arai60/pull/18/files
- 50行くらいからなかな読むのがしんどくなってくる
  - 元々のアルゴリズムの馴染み具合が良くない
  - コードを読んで理解して自分の頭で動かす部分の負荷を感じる
- この練習を通してコードを読んで理解するペースも上げていきたい
- コメントも一緒に読んでいるのが良くない気がしてきたのでまずはfileだけ見て中身を理解してからコメントを見るようにする


- コードを読んで変えたいところは特になかったがUnionFindでもやってみる
  - find(rootのparentを返す)
  - union(小要素のareaの合計値を返す)
  - ほぼ丸写しになってしまいそうだったのでせめてもの工夫として二次元配列でやった(参考:https://github.com/mamo3gr/arai60/pull/18/files)
    - 二次元だと値を取り出すのが大変だったので1次元にならしてやったほうが良さそう
  - やっていることはわかるが結構複雑に感じるし実装も長くなる
  - 
ChatGPTのワンポイントアドバイス
```
Union-Find で 値を持たせると：
  parent の向き
  値を足す先
  root の定義
この3つが 完全に一致していないと壊れる
```
xとyの面積で入れ替える理由
```
これが union by size / rank です。
  効果
  木の高さを抑える
  find の再帰が浅くなる
Python だと RE / TLE 回避に効く
```
- step2で1時間30分掛かった

## step3
- LANDとWATERの定数をどこに書くか気になった
- 関数内で書いていたがグローバルな設定なはずなので一番外に書いた方が良いように思った
