https://neetcode.io/problems/count-connected-components/question
で代用
## step1
- 絵が嘘つきすぎてて問題文読み間違えているのか何回も確認する羽目になった
- 問題文全体を和訳したら流石に絵がおかしいことに自信が持てたので英語もっと自信持って読みたい
- [200]や[695]でやったようにしたら解けそう
  - 全てのnodeをunvisited_nodeに入れておく
  - 下記をunvisitedがなくなるまでloopさせたらOK
    - unvisitedからpopして連結している部分をedgeから探していく
    - 連結している部分もunvisitedから取り除く
    - その際にカウントを増やす
  - 最後にカウントを返す
- 20分ほどで書けた
- 辺を管理する方法はdefaultdictの他に二次元配列も選択肢にあった
  - 二次元配列だと空の部分が無駄になるのであまり使いたくない気持ちだった
  - 辺が多い場合はあまり変わらないが、辺が少ない場合はdefaultdictの方がサイズが空間計算量が小さくて済むと思った
  - step2で確かめてみる
  - 時間計算量はedgeの格納でO(m)、幅優先探索でO(n+n)だと思う(node(n)edge(m))
  - 空間計算量はedgeの格納でO(m)、幅優先探索でO(n+n)だと思う(node(n)edge(m))

## step2

## step3

