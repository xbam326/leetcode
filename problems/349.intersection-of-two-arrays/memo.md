## step1
- setの積集合を提出したら良さそうO(min(len(nums1),len(nums2)))なのでO(N)
- s1 & s2　or s1.intersection(s2)で解けそう
- 他の選択肢がないか考える
- 片方をsetにしてforで存在した場合に答えにするパターン
- 片方はsetにしないと1つの要素を調べるのでO(N)使ってしまうので時間がかかりそう

## step2
- 他の人のコードを見てみる
- intersectionを実装する課題と認識する方が良さそう
- https://github.com/Hiroto-Iizuka/coding_practice/pull/13
  - set.intersection()の引数はSetだけでなく、 Iterable でOK
    - そうすると小さい方をSetにしたくなる感覚はもっておきたい
    - list => setに変換するコストとfor文を若干多く回してsetの判定をするコスト感覚を身に付けたい
      - 大きい方をSetにする場合と小さい方をSetにする場合で確認する

小さい方を10,大きい方を10**7として比較したところ下記
メモリも実行時間も全く違う
10**7のlist=>setで2.4秒と560MB掛かる
10**7で3秒かかる
```py
[big set ∩ small]
  set build time: 2.406463 sec
  set build peak memory: 561.17 MB
  intersection time: 0.000010 sec
  intersection peak memory: 0.00 MB
  result size: 10

[small set ∩ big]
  set build time: 0.000008 sec
  set build peak memory: 0.00 MB
  intersection time: 0.000005 sec
  intersection peak memory: 0.00 MB
  result size: 10
```


- https://github.com/mamo3gr/arai60/pull/13/files
  - ソート済みの場合も考えられている
  - `assert common == sorted2[j]`の書き方が勉強になった
  - ここにくるときは必ずこうなっていますよというコメントのような感じで受け取った
  - 最終的には再帰のような感じで要素数を入れ替えている

- https://github.com/Yuto729/LeetCode_arai60/pull/18/files
  - `大きいリストの場合それをsetにするのはコストが大きい場合がある. setは内部的にはハッシュテーブルを用いて実装されているので,大きい集合に対してはそれだけハッシュの衝突&リサイズが起きる.`
    - c言語のコードはなんとなくしかわからなかったが、上記のコメントはイメージできたので大きいSetを使おうとする場合には上記の操作がされていることを念頭においておきたい

- https://github.com/komdoroid/arai60/pull/3/files
  - コメントでのやり取りの中で、取り組んでいるマインドが重要だと再認識した。

- https://github.com/yas-2023/leetcode_arai60/pull/13/files
  - `自分が読んだところ、nums1_value, nums2_valueが、深いwhilei < len(nums1) and nums1[i] == nums1_value:を読んでいる辺りぐらいで何の値だったか、頭のキャパから漏れてしまいました。`
    - 読んでいる人の感覚を言語化されていてとても良いコメントだと思った。

- https://github.com/naoto-iwase/leetcode/pull/13/files
  - intersectionの実装のリンクとPythonでの翻訳が勉強になった。
  - 追加質問の例なども勉強になった。


- suggestされて気になって調べたが、`intersection_update`という呼び出しもとのsetを積集合に書き換えるメソッドもあるみたい(`&=`も同じ)
  - 今回は実装上はどちらでも問題なさそうだが、一回上書きしてlistにして返すよりはそのまま積集合をとったままリストで返した方がぱっと見でわかりやすそう


## step3
- コード自体は短いのですんなりかけた
- 今回の問題の設定でnumsの数がさらに大きい場合は、step2で見たsetにしない方法などを検討する必要がありそうだと思った

