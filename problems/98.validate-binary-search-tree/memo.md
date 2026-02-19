## step1
- 最後にleft,rightに行った箇所が重要な気がした
  - 常に下記を満たす必要がある
    - 最後にleftに行った箇所のval未満でなければならない
    - 最後にrightに行った箇所のvalを超える値でなければならない
  - 幅優先探索をする
    - 管理するnodeとless_than,more_thanを管理すれば良さそう
  - NoneはTrueなのかFalseなのか
    - `The number of nodes in the tree is in the range [1, 10^4].`となっているが、型はOptional
    - 一旦Noneも入る想定にする
    - 個人的にはFalseにしたい
      - Trueの判定を行なった後でNoneのことを考慮したくない
- 10分ほどでかけた

