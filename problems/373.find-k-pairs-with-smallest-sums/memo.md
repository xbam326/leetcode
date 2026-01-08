## step1
- 一旦愚直に解く方法を考える
- 選び方はnums1.length*nums2.length通りで、合計でsortする場合O(NlogN)
- 10^5*10^5 + 10^10log10 が大体 10^10(1+3.1)で1秒間に10^8回計算できる場合は410秒でTLE

- 改善案
  - 取り方的にkを超えるindexは無視して良さそう
  - その場合でも4.1秒でTLEしそう
  - 全てのパターンを列挙するので1秒掛かる
  - 一旦実装したが、Memory Limit Exceededになった

```py
def kSmallestPairs(
    self, nums1: List[int], nums2: List[int], k: int
) -> List[List[int]]:
    sum_combibations = []
    for num1 in nums1[:k]:
        for num2 in nums2[:k]:
            sum_combibations.append([num1 + num2, [num1, num2]])

    sum_combibations.sort()

    return [combination for [_sum, combination] in sum_combibations[:k]]
```

- 愚直に列挙するやり方は無理そうなので前から数字を見ていき、取り方のルールを整理する[nums1のindex, nums2のindex]とする
  - 1番目の答え: [0,0]
  - 2番目の答えの候補:[0,1] or [1,0]
  - 3番目の答えの候補
    - 2番目の答えが[0,1]: [1,0] or [0,2]
    - 2番目の答えが[1,0]: [0,1] or [2,1]
  - 4番目の答えの候補
    - 3番目の答えが[1,0]2番目の答えが[0,1]: [1,1] or [2,0] or [0,2]
- n=>n+1の時にindexが戻ることがあるのが嫌すぎる
- これまでの履歴から答えの候補になるindexは決まっているのでその中から都度選んでいくのがいい？
- 合計とindexをheapqに入れておいてpopしていく作戦
  - 最初の提出では重複して同じペアをカウントしてしまったが、その後修正したらAcceptedになった

## step2

## step3

