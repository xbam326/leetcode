## step1
- (step1)二重ループにするとO(n2)で解けそう
  - 全部回すと10^8/2くらいでpythonでもギリギリいけそう
- (step1-2)sortしてあったら二分探索で片方を見つけた時に二分探索で答えを探せそう
  - ソートでO(NlogN)、N回二分探索でO(NlogN)
  - indexをつけて、sortするには下記のようにするみたい
  - 実装したが、indexずらすのとかで結構ごちゃごちゃしたコードになった
```py
indexed_data = list(enumerate(data))

# 値（タプルの2番目の要素）でソート
# 値が同じ場合は元のインデックス（タプルの1番目の要素）で安定ソートされる
sorted_indexed_data = sorted(indexed_data, key=lambda item: item[1])
```


- (step1-3)いやそもそも1回のfor文でこれまで辿ってきた履歴に求める数があるかどうかで答えが出せるはず
  - 出てきた数をkey,indexをvalueにしておく、答えは1つに求まるのでindexの上書きは気にしなくていい

leetcode上での数値は下記
O(n2)の解法:1716ms
O(nlogn)の解法:111ms
O(n)の解法:0ms
## step2

## step3

