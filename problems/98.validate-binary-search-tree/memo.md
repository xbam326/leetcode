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

## step2
- 再帰でも書ける気はする
  - どれか1つでもFalseになったらダメなので`and`で繋いでいけば良い？
  - 一旦書いてみる
    - 10分ほどで書けたがhelperの子の有無をもっと上手く書けるかもしれない
    - 数字の判定を先に書くことでFalseが入った場合に早めに打ち切られるようにした
- 他の人のコードを見る
- https://github.com/mamo3gr/arai60/pull/26
```
ところで `root is None` なときはどちらなんだろうか。もはや木ですらないし、比較する値もないが…。  
→Geminiと議論したところ、空の木は二分探索木としてよいみたい。理屈としては、ノードがひとつだけの木を考えたとき、そのsubtreeも二分探索木なはずで、subtree=空の木だから。  
Web上の資料を探してもらったが、明確に定義としてそう書いてあるものは見つけられなかった。
```
  - 同じ部分が気にできていたが、結論は違っていた。`そのsubtreeも二分探索木なはず`これは確かに
  - `何が分かりにくいかを言語化しておく。`こういう姿勢を持てるようになりたい
  - `inf`をmath.infでも書けるのは知っておく
- https://github.com/huyfififi/coding-challenges/pull/39/changes#diff-ac2b937f26131bdaf8a2c0d3709d0befa4ae53c7efb9f6efbceb62567acc9c75
  - `if node is None: continue`これは選択肢になかった。子がNoneの場合でも追加しておいて、チェックする際にcontinueする方法
- https://github.com/plushn/SWE-Arai60/pull/28/changes
  - `yield_from`知らなかった
    - https://docs.python.org/3.14/reference/expressions.html#grammar-token-python-grammar-yield_from
  - 再帰に苦手意識があるので組み合わさると結構読む時に身構えてしまう
- https://github.com/Kaichi-Irie/leetcode-python/pull/29/changes
  - `Noneチェックはpop後にやる他、append前にやる方法もあります。一応速度の面ではappend前にやった方がわずか速いことになりますが、趣味の範囲だと思います。pop後にやる方が大抵コードはシンプルになる気がします。`先ほどの気づきが一般化されて言語化されていた。このように言語化して理解していきたい。

## step3
- step1の変数名を修正した
- 処理時にNoneの判定をするようにした

