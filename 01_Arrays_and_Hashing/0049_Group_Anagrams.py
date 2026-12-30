'''
Solution:
- 核心想法（Sorting + Hash Map 分組）：
  Anagrams 的字母組成完全相同，將每個字串依字母排序後（如 "eat"、"tea"、"ate" -> "aet"）
  作為 dict 的 Key，即可讓同一組的字串天然對應到同一個位置。

- 原本的想法與除錯歷程：
  [初版草稿]
  1. 變數命名為 dict：會覆蓋內建型別 dict，應改名為 groups。
  2. 寫 dict[sort(strs[i])] = strs[i]：
     - Python 沒有全域函式 sort()，應改用 sorted()。
     - Value 若直接存單一字串會覆蓋舊值，必須改成 list 用 .append() 收集同組字串。
  3. 想先 sort dict 再跑第二個 for 迴圈分組：
     - 多餘：在第一個迴圈邊寫入 groups[key].append(s) 就已經完成分組，不需要再對 dict 排序，也不用自己維護 output = [[]] 去比對。
     - dict 不能用數字位置存取（如 dict[1]、dict[I]），且 output = [[]] 在 i >= 1 時會 IndexError。

  [第二版修正時遇到的錯誤]
  1. key = sorted(str) 會報 TypeError: unhashable type: 'list'：
     sorted() 對字串排序回傳的是字元 list（如 ['a', 'e', 't']），list 不可當 dict 的 Key。
     修正：改用 "".join(sorted(s)) 轉回字串（或 tuple(sorted(s))）。
  2. if not groups[key]: 會報 KeyError：
     Key 尚未存在時直接取值 groups[key] 會當場報錯，不會回傳 False。
     修正：改用成員運算子 if key not in groups:。
  3. for i, str in enumerate(strs): 覆蓋內建 str 且未用到索引 i：
     修正：直接寫 for s in strs:。

- 最終解法（dict / defaultdict(list)）：
  單次遍歷 strs，對每個字串 s：
  1. 算出共同特徵 key = "".join(sorted(s))。
  2. 若 key not in groups，先初始化 groups[key] = []（或改用 collections.defaultdict(list) 自動建立）。
  3. groups[key].append(s)。
  最後直接回傳 list(groups.values())，即為題目要求的二維串列（不限順序）。

- 進階優化備忘：
  若限定字元僅為小寫英文字母，可改用長度 26 的字母出現次數轉成 tuple(count) 當 Key，
  省去每個字串排序的 O(k log k)，總時間複雜度可降為 O(n * k)。

Time Complexity: O(n * k log k)
  設 n 為 strs 的字串數量，k 為單一字串的最大長度。
  走訪 n 個字串，每個字串執行 sorted() 需 O(k log k)、"".join() 與計算字串 hash 需 O(k)，dict 查詢寫入與 list.append() 平均皆為 O(1)。整體由排序主導，為 O(n * k log k)。

Space Complexity: O(n * k)
  最壞情況下每個字串皆不同組，groups 需儲存所有原始字串與對應的排序 Key，加上回傳的二維串列，總額外空間為 O(n * k)。
'''

class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        groups = {}
        for s in strs:
            key = "".join(sorted(s))
            if key not in groups:
                groups[key] = []
            groups[key].append(s)
        return list(groups.values())

if __name__ == "__main__":
    strs = ["eat", "tea", "tan", "ate", "nat", "bat"]
    solution = Solution()
    result = solution.groupAnagrams(strs)
    print(result)  # Output: [['eat', 'tea', 'ate'], ['tan', 'nat'], ['bat']]