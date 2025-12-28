##step1

- 答えになる連結リストを空で用意しておいて、重複しているやつを除くのでnodeを精査した上でokになったら、末尾に足していく方針が自然だと思った
- 精査する際には調べているNodeの値と、次のNodeの値を比較して異なっていた場合調べているNodeは末尾に追加していいNodeとする(条件1)
  - これではダメで1,2,2,3 の場合に2回目の2を通してしまう
  - 最後に出てきたNodeの値を保持しておいて現在のNodeの値と比較し異なるという条件も必要(条件2)
- headは最初に出てきた時に保持しておきたい
- 最後は今まで出てきた数字と異なっていたら足すようにする
  - 最後だけ別で処理するの綺麗じゃない気がする
  - 末尾を特別に処理するのではなく,条件1を次のNodeが存在しない場合はTrueとすれば良さそう
  - 条件2を満たさない場合は全てダメなのでこっちを先に処理した方が綺麗になりそう
  - 同じ変数名を使い回したらだめかもしれない
  - 下記のように書きたいが初回のheadのnextが繋がっていかない
  ```
  class Solution:
    def deleteDuplicates(self, head: Optional[ListNode]) -> Optional[ListNode]:
        targetNode = head
        distinctNumNode = None
        distinctNumNodeHead = None
        lastVal = -float("inf")

        while targetNode:
            if targetNode.val != lastVal:
                if targetNode.next is None or targetNode.val != targetNode.next.val:
                    distinctNumNode = ListNode(targetNode.val)
                    # headが見つかっていない場合はheadに保持しておく
                    if distinctNumNodeHead is None:
                        distinctNumNodeHead = distinctNumNode
                    else:
                        distinctNumNode.next = ListNode(targetNode.val)
                        distinctNumNode = distinctNumNode.next
            lastVal = targetNode.val
            targetNode = targetNode.next

        return distinctNumNodeHead
```
したでheadから繋がるようになったが1,2,2の時に1,2,2のWAが出る、
```
class Solution:
    def deleteDuplicates(self, head: Optional[ListNode]) -> Optional[ListNode]:
        targetNode = head
        lastVal = -float("inf")
        distinctNumNodeHead = None

        while targetNode:
            if targetNode.val != lastVal:
                if targetNode.next is None or targetNode.val != targetNode.next.val:
                    # headが見つかっていない場合はheadに保持しておく
                    if distinctNumNodeHead is None:
                        distinctNumNode = targetNode
                        distinctNumNodeHead = targetNode
                    else:
                        distinctNumNode.next = targetNode
                        distinctNumNode = distinctNumNode.next
            lastVal = targetNode.val
            targetNode = targetNode.next

        return distinctNumNodeHead
```

変数で値がどの時点でどこまで保持されているかの理解が浅く、nodeをうまく繋げられていない
上でdistinctNumNodeHead.next = Noneとするとheadから繋がらない😭😭😭

一回他の人のコードを読んだ
https://github.com/Hiroto-Iizuka/coding_practice/pull/4/files
僕は答えのheadが何になるかわからなかったのでdistinctNumNodeHeadをNoneで初期化して、最初のnodeが見つかった時に入れるようにしたが、最初に答えを保持するための連結リストを作って最後に最初に作った連結リストの.nextから返すのはいいアイデアだと思った
答えのheadかどうかで場合分けする必要がなくなるので処理が楽になる

一旦自分の解放の延長線上でどこが悪いのかをChatGPTできいた
```
if distinctNumNodeTail:
    distinctNumNodeTail.next = None
```
付け替えた後に、元々付け替えたNodeにはnextがついていたものを切り忘れているのが良くなく、上記を追記したら通るようになった

