## step1
- 幅優先探索で行けるのではないかと思ったがどうか？
制約
- wordListが5000
- 単語は1~10文字
- beginWord != endWord
- 単語リストの重複はなし
- beginWordはwordListの中になくてもいいが、endWordはないとだめ

- 文字を1つ変えたものを探すのが結構大変そう
  - 都度判定する場合は5000単語を確認する場合5000*10(何番目の単語が変わるか)で50000回
  - 遷移可能な単語を算出して(25**10)から単語リストから照らし合わせることもできるが単語の算出が大変すぎるのでありえなさそう
- 二次元配列or辞書(word_to_next)を持っておいて連結を管理する(無向グラフだと考えて)
- その後に幅優先探索するとできそう
- 下記でTLE
```py
#
# @lc app=leetcode id=127 lang=python3
#
# [127] Word Ladder
#

# @lc code=start
import collections


class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: list[str]) -> int:
        word_to_neighber = collections.defaultdict(set)
        word_list_with_begin = wordList[:]
        word_list_with_begin.append(beginWord)

        for index, word in enumerate(word_list_with_begin):
            for neighber_candidate in word_list_with_begin[index + 1 :]:
                if self._is_adjacent_pair(word, neighber_candidate):
                    word_to_neighber[word].add(neighber_candidate)
                    word_to_neighber[neighber_candidate].add(word)

        # endWordは必ずwordListに含まれなければ到達不可
        if not word_to_neighber[endWord]:
            return 0

        transformation_word_count = 1
        neighbers = set([beginWord])
        visited_words = set([beginWord])
        while neighbers:
            print(neighbers)
            if endWord in neighbers:
                return transformation_word_count
            next_neighbers = set()
            for neighber in neighbers:
                for next_neighber in word_to_neighber[neighber]:
                    if next_neighber not in visited_words:
                        next_neighbers.add(next_neighber)
                        visited_words.add(next_neighber)

            neighbers = next_neighbers
            transformation_word_count += 1

        return 0

    @staticmethod
    def _is_adjacent_pair(word1, word2):
        assert len(word1) == len(word2)
        diff_character_count = 0
        for i in range(len(word1)):
            if word1[i] != word2[i]:
                diff_character_count += 1

        return diff_character_count == 1
# @lc code=en
```  
- 時間計算量はword_to_neighberの作成でO(n^2) 1/2n(n+1) * 10 n=5000の時約5000*2500*10 = 1250万
- 幅優先探索はN＋Nなはずなので改善の余地としては遷移可能かを判定する箇所？
- 良い方法が浮かばなかったのでChatGPTに聞いた
  - ★ ワイルドカード中間表現を使う
  - ワイルドカードの表現をkey,valueのsetに元の文字列？
  - patternを毎回作るのがめんどくさい気がする
  - word_to_patternも用意しておくのは？
  - 新しい辞書を作成するコストは掛かるが探索する際の時間が1/文字の数にできる？(step1-2)
  - 実行時間はあまり変わらなかった
    - patternsの中に次の単語が含まれる割合が小さすぎる&元の単語を毎回拾いvisited_wordsの条件でskipする回数が支配的？

## step2
- 他の人のコードを見てみる
- https://github.com/mamo3gr/arai60/pull/19/files
  - 選択肢のまとめがすごくわかりやすかった
  - `whileブロックの主役を明らかにする。` 意識したい
  - `for c1, c2 in zip(word1, word2):` zipも使えるようにしたい
  - 関数に細かく分かれてあって洗練されているように感じる
- https://github.com/Yuto729/LeetCode_arai60/pull/25
  - 先ほどのコードもそうだがデータを作成して操作する部分をクラスにするとスッキリ見える
  - `Python の場合は、タプルも dict の Key にできるのでそれも一つかなと思います。`覚えておく
  - `最短経路の単語列をすべて返す => バックトラック`最短経路の復元のやり方は思い出したい
  - `wordListが非常に長い場合 => 1つのパターンあたりの要素数が平均して多くなるので, 小文字アルファベット26文字を総当りするほうが良くなるかもしれない` 確かに文字の長さが短く、wordListが非常に長い場合は有効かもしれない
  - `この辺り、コードの大筋から外れて単に網羅的に1文字入れ替える作業が挟まるのが読みにくさを感じました。`僕にも当てはまっている
- https://github.com/yas-2023/leetcode_arai60/pull/20
  - `文字列を2箇所以上で結合するときは、二項演算子+よりf-stringの方がパフォーマンスが優れており、Google Style Guideでもf-stringによる結合が推奨されているそうです。`読みやすさもf-stringの方が優れていると思うので積極的に使っていきたい
- https://github.com/naoto-iwase/leetcode/pull/19/files
  - `これはlistでもいいのではないかと思ったのですが、wordList内に重複がある場合（今回の問題では全てunique仮定ですが）に無駄な探索を減らすためということでしょうか？`自分もListで良い時にsetを使うことがあるが、コストの観点を見ていなかった。
  - `setの初期化は以下のようにも書いてもよさそうです` {initial}と書けるのを覚えておく

## step3
- 頭の中で整理できてきた気がする
- インデントのミスがあったりしたが見返して処理がイメージできるのでミスに早めに気づけた
- 1回書くのに10分~5分はかかっている

