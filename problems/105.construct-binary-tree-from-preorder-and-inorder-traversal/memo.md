## step1
- `preorder`,`inorder`がわからなかったのでChatGPTに聞いた。なんとなく思い出した。
preorder: 根 → 左部分木 → 右部分木
inorder: 左部分木 → 根 → 右部分木
- 上の流れを見るとpreorderの先頭は常に現在のrootになっているのでそれをinorderで見つけるようにするとかすればいいのかもしれない
  - step1. rootを見つける
  - step2. leftを見つける
    - preorderのrootの右隣がある場合はleftが存在
    - inorderのrootが出てきたところまでの中と一致するかどうか
  - step3. rightを見つける
    - inorderのrootの右隣が存在する場合はrightが存在
- `preorder and inorder consist of unique values.`この条件が無い場合はめちゃ難しくなりそう
- 配列は1 <= preorder.length <= 3000なのでNoneの場合はなし
- 15分ほどで解けたがこれを分かりやすく読みやすく書くのは難しそう
- 値がuniqueではない場合を考えたが、エラーが出たら、rootのindexを見る際に+1番目を確認するという場当たり的なものしか浮かばなかった


## step2

## step3

