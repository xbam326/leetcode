## step1
- エレガントな解法は思いつかなかった
- 2つとも数字に直して、足して一番大きい桁から新しく、連結リストを作る方法しか思いつかなかった
- 一回書いてみる
- 最後小さい桁からheadに入れないといけないので合計の数字を文字列にして逆順で取り出す
- headを特別に処理したくないので、前回勉強したdummy.nextを使ってみた

```
  def addTwoNumbers(
        self, l1: Optional[ListNode], l2: Optional[ListNode]
    ) -> Optional[ListNode]:
        l1_toal = 0
        l2_toal = 0

        order = 0
        while l1:
            l1_toal = l1_toal + l1.val * (10**order)
            l1 = l1.next
            order += 1
        order = 0

        while l2:
            l2_toal = l2_toal + l2.val * (10**order)
            l2 = l2.next
            order += 1

        total = l1_toal + l2_toal

        total_string = str(total)

        dummy = ListNode()
        node = dummy
        for num in total_string[::-1]:
            node.next = ListNode(int(num))
            node = node.next

        return dummy.next
```

- 解いた後再度確認すると最初に読んだ際に問題を誤読していて、小さい桁から値が入ってくるのであれば普通に足していけばいい気がしてきた
- 出た順に足していった

## step2
- 変数名や処理も改善する部分がなさそうだと思ったので、他の人のコードを見てみる
- このくらいなら関数化しなくてもいいのかなと思った
- 関数化するなら合計の数字の繰り上げ処理のところとか、加算部分を関数化すると思う
  
- https://github.com/tNita/arai60/pull/6/files
```
    [nits]
    self に依存しないことを明示するために @staticmethod にする、というのもありそうです。
```
  - 勉強になった。selfに依存しない場合@staticmethodと明記する。普段の業務でTSで開発しているとstaticとよく書くがpythonで開発していないためあまり気にしたことがなかったので気にしたい
  - 計算量書くのは良いので真似する

- https://github.com/Yoshiki-Iwasa/Arai60/pull/4
  -  私のコードではhasCarryとしてbooleanにしていたが、他の局面では繰り上がりは2以上になることがあるので今後の拡張性を意識してint型のcarryを使った方がいいかも？
- https://github.com/yus-yus/leetcode/pull/5/files/91f344d110d2dc8ce7982065314a25afec963cc9#r1944795971
  - `carry, digit = divmod(total, 10)`
  - divmodという組み込み関数を知らなかった
  - よくやる作業だし知らなくても関数名から意味がわかるので使っていきたい
- https://github.com/yus-yus/leetcode/pull/5
  - 下記のように書く
    ```
    if not l1:　l1 = ListNode(0)
    if not l2:  l2 = ListNode(0)
    ```
  - 私の今のコードの場合whileの後の4行が不要になりスッキリするので採用する
  - 他の人が見た場合でも伝わるはず
- https://github.com/SanakoMeine/leetcode/pull/6#discussion_r1901296375
  - この指摘はされないように気をつけたい
    - 意図せず書いた場合はかなり印象悪くなりそう
    - 数字や文字列は気にしなくてよくて、配列やobjectの場合は気にしているがある程度は慣れているので問題なさそうだが、LinkedListとかはかなり不安感ある
- https://github.com/mamo3gr/arai60/pull/5/files
  - この方のコード見やすいのと他の方のコードについたコメントで気をつける点が全て反映されているような理想的なコードに見えた
    - zipは見たことある,zip_longestは知らなかったが自分で書けるようになると今回のようなケースで便利
    - yieldは説明見てもあんまりピンとこないから怖くて使ってない
      - 特にreturnや末尾で処理が止まらないところがいかつすぎる
      - これ見たらイメージ湧いたかもしれない(https://qiita.com/shun_sakamoto/items/5f13fa96701ba3727dc0)
- これはyieldやzip_longestを使ってて上級者の書き方だと思った
```
def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
    def generate_digits(l):
        while l:
            yield l.val
            l = l.next
    dummy = ListNode()
    node = dummy
    carry = 0
    for num1, num2 in zip_longest(generate_digits(l1), generate_digits(l2), fillvalue=0):
        total = num1 + num2 + carry
        node.next = ListNode(total % 10)
        node = node.next
        carry = total // 10
    if carry:
        node.next = ListNode(carry)
    return dummy.next
```

- 一旦下記を対応する
  - 番兵
  - divmod
  - carryをintにする
  - 元の引数を変えない

空間計算量: O(n)
時間計算量: O(n)

## step3
- 何回も消して書くと頭のリソースの使用量がだんだん小さくできている感覚がある

