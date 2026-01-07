## step1
- pythonのCounterでできないのか？
- Counter.most_common()でできそう
- https://github.com/python/cpython/blob/a8e814db96ebfeb1f58bc471edffde2176c0ae05/Lib/collections/__init__.py#L571
- 内部で_heapq.nlargestを使っており、計算量はO(nlogk)

```py
for num, _count in counter.most_common():
    frequent_nums.append(num)
    if len(frequent_nums) == k:
        break
```
- 上記のように書いたが、forのindexをとるときは普段enumerateを使うようにしているが、今回の場合は下記のようになり少しわかりにくいかなと思って上記にした

```py
  for index, (num, _count) in enumerate(counter.most_common()):
      frequent_nums.append(num)
      if index == k - 1:
          break
      
  return frequent_nums
```


## step2

## step3

