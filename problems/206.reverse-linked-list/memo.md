## step1
- headはnextをNoneに、それ以外はnextを一つ前の要素に変える
- stackとなっているが、一つ前以外の履歴は保持しなくていいのではないか？
- 最後に元々のnextがNoneの要素が見つかったらそれをheadにする
  - よりもNoneを見たらdummy.nextに入れてそれをheadにした方がNoneが入ってきた時に場合分けがいらない
- 実装しようとするとめちゃ頭こんがらがるので一旦整理したい
- まず一番楽そうなstackでやってみる
  - 全部stackに詰める
  - 詰め終わったら末尾をheadにする
  - popしてnextをstack[-1]にしていき、最後はnextをNoneにする
  - 気になるところ
    - 最初だけ別で処理しているのをやめたい
    - reversed_headがNoneの時(whileの初回)に最後にreversed_head = nodeにすればいいことに気づいた

## step2

## step3

