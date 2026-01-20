## step1
- 合計してkになる配列の選び方を何通り作れるかという問題
- nums.lengthが2*10^4なので全探索は無理そう
- Counterを使ってkeyに合計の数字、valueに現在のパターン数を表すと解けそう？
  - 元々のkeyのvalueにloopで回ってきたnumを足してkey+num = 
  - O(N^2)で解けそう
  - counterじゃなくて普通のdefaultdictでいい
  - for文を回すときに更新したkeyを使うとバグってしまいそう
  - いい感じではないがdictを更新する時用のdictを毎回作る
  - sequenceという条件を見落としていた。。。
  - 下記に書いて成仏する
```py
import collections


class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        sum_to_patterns = collections.defaultdict(int)
        sum_to_patterns_before_update = sum_to_patterns.copy()

        for num in nums:
            for sum_ in sum_to_patterns_before_update.keys():
                sum_to_patterns[sum_ + num] += sum_to_patterns_before_update[sum_]

            sum_to_patterns[num] += 1
            sum_to_patterns_before_update = sum_to_patterns.copy()

        return sum_to_patterns[k]
```

- sequenceの場合は視点と終点の取り方で1/2N^2通りくらいあり
- 合計の数字を計算するときに毎回計算すると時間がかかるので累積和を取っておくと1回のloopでO(1)で計算できるのでうまくいきそう
  - 2*10^8程の計算だがTLEしてしまう、、、
  - これ以上早い方法が思いつかない、と思ったが累積和を一旦累積和をkey,出てきた回数をvalueのCounterにしておいて、startPointだけfor文を回して出てきた数字のカウントを減らしていくようにすればいける？
  
バグをとるのでめちゃめちゃ時間がかかっている(20分以上。。。)
現状は下記だがなぜダメかわからない
```py
import itertools
import collections


# @lc code=start
class Solution:
    def subarraySum(self, nums: list[int], k: int) -> int:
        accumlate_nums = list(itertools.accumulate(nums, initial=0))
        remain_accumlate_counter = collections.Counter(accumlate_nums)
        # print(remain_accumlate_counter)
        total_patterns = 0
        for start in range(len(accumlate_nums) - 1):
            accumlate_num = accumlate_nums[start]
            remain_accumlate_counter[accumlate_num] -= 1
            total_patterns += remain_accumlate_counter[k - accumlate_num] 
            print(remain_accumlate_counter)
            print(start,accumlate_num,total_patterns)


        return total_patterns
```
- `k - accumlate_num` => `accumlate_num + k`だった、、、
- 諦めてChatGPTに聞いてしまった
- バグらせるとだいぶ疲労感が溜まるので早く見つけられるようになりたい
- 今回だと数式の条件が誤っていると早めに検討をつけられるようになりたい

## step2

## step3

