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

## step3

