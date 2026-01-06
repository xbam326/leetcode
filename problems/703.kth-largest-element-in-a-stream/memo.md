## step1
- 二分探索木みたいなのに追加していって調べるのがいいのか？
  - 普通のリストだと追加が遅いと思った
- 計算量がだいぶうろ覚え
- とりあえず最良ではないけど毎回並び替えて解くようにする
- sortが出てくるたびsortとsortedどっちがどっちだったかと降順・昇順どっちがデフォルトだったか毎回調べてる
- sort済みなのでbisect.insort()で追加していくO(logN)だったと思う
  - 調べたら場所を調べるのはO(logN)だが追加はO(N)でやっぱり遅い
  - 同じ数値だった場合左から追加か右から追加かは今回気にしない
    - insortはinsort_rightと一緒みたい
  - importのやり方も好まれるやり方がありそう
- https://note.nkmk.me/python-list-clear-pop-remove-del/
- k番目を取り出す時にpopを使う時に末尾に近いほど計算量が少なくて済むので今回は小さい順に並んでた方が最悪計算量がマシになりそう
  - 実際にはどのくらいの倍率かどうかを調べる必要がありそう
  - VS Codeの拡張のtestが動かなくなった
  - 抜き出さなくてよかった
  - それなら毎回上位kだけ保持すればいい
  - pop(0)はやっぱり遅い
  - pop()にするためには値を全て負にして入れないといけなくなり手間がかかる。。。
## step2
- heapqを使うと良いみたい
  - 追加時にO(logN)
  - K番目に大きい/小さい値heapq.nlargest(k, iterable) / nsmallest(k, iterable): (O(NlogK)) (Kが大きい場合は効率的) 
  - 一旦step2-1としてheapqの使い方を調べて解いてみる
    - 多分やりたいことは合ってるはずだが、TLEした
    - 計算量は最初heapq.heapifyでO(N)、addでO(NlogK)
    - step1では最初のsortでO(NlogN),addでbisect.insortでO(N)でKが大きい時にstep1の方が早かった
    - 今回の問題ではNと比較してKが小さいとかないので上位のみでカットする方法は最悪計算量は変わらなさそう
      - 遅くなりことはおそらくないのでやれるならやった方が良い？
      - 最小値の取得はheap[0] (最小値の取得): O(1)で行えるのでそこで早くなる(step2-2)
        - これで劇的に早くなった26ms(メモリは25.71MB)
        - step1も27msであまり変わらない(メモリは23.65MB)
    - どっちが良いか考えたい
  - 一旦他の人のコードを見る
  - https://github.com/Hiroto-Iizuka/coding_practice/pull/8/files
    - pushしてpopするための効率的な関数heapq.heappushpopがある
  - https://github.com/mamo3gr/arai60/pull/8/files
    - 全部入れてカットする方法はO(NlogN)で毎回カットする方ほうはO(NlogK)になる
  - https://github.com/Yuto729/LeetCode_arai60/pull/14/files
    - 計算時間が書いてあるのが良いと思った
    - addにカットまで集約する
    - 自前での実装はやっておくと、より親と子の位置関係などのイメージがつきそう
  - https://github.com/kazizi55/coding-challenges/pull/8
    - `時間計算量から、どのくらいの処理時間がかかるか推定することをおすすめします。推定の方法は過去のコードレビューコメントにあると思いますので、探すことをおすすめします。`
      - 処理時間の計算までしてなかったので、やるようにする
    - `self.k -> self.capacity、self.top_k_nums -> self.largest_nums`
      - 問題文のkを使うので問題はないと思うが、kという表記がない場合はcapacityはすごく良いと思った
  
## step3
- 詰まることなくかけた
- heapの計算量と操作をイメージしながら解いた




## TODO
[] 自作heapの実装