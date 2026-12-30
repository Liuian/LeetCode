# Space and time complexity
## Time complexity of `set/dict` lookup is $O(1)$

Python 的 `set`, `dict` 底層由雜湊表（Hash Table）實作，檢查元素是否存在（如 `val in rows[r]`）的**平均時間複雜度為 $O(1)$**，最壞情況為 $O(n)$：

* **雜湊換算直接跳轉（平均 $O(1)$）**：透過 `hash(val)` 將元素直接換算成記憶體「門牌號碼」，不需像 `list` 從頭翻找，無論集合多大都能瞬間定位。
* **雜湊碰撞退化（最壞 $O(n)$）**：當不同元素被分配到同一個儲存桶（Bucket）時，需逐一比對而退化為 $O(n)$；但 Python 會自動擴容並加入隨機雜湊種子，實務上極罕見。


## Time complexity of `sorted()` is $O(n \log n)$

Python 的 `sorted()`（Timsort）核心建立在分治法（Divide and Conquer）的合併排序概念上，其運算量由「層數」與「每層工作量」相乘決定：

* **總共有 $\log n$ 層（對半切分與合併）**：如圖所示，資料每次對半切分、再兩兩合併，從 $n$ 個元素一路切到剩 $1$ 個元素，總共只需經過 $\log_2 n$ 層。
* **每一層都要花 $O(n)$ 時間**：在每一層進行「合併排序」時，都必須把該層所有的 $n$ 個元素逐一比大小並放進新位置。
* **總時間相乘**：$\text{每層 } O(n) \times \text{共 } \log n \text{ 層} = O(n \log n)$。
* **比較排序的理論極限**：只要是透過「兩兩比較元素大小」來排序的演算法，在一般亂序資料下，$O(n \log n)$ 已經是數學上的最快極限。

* <img src='./images/sort.png' width=400>

# Tips on solving problem
## Method for Early Return

eg. 0242_Valid_Anagram

在進行字元頻率統計前，先加上 `if len(s) != len(t): return False` 進行長度預檢，能有效加快實際執行速度，其效益由「讀取成本」與「提前終止」決定：

- **取得字串長度只需 $O(1)$ 時間**：Python 的字串物件在建立時就直接記錄了長度屬性，因此呼叫 `len()` 只需讀取該數值，不需從頭到尾走訪字元。
- **觸發提前終止（Early Return）**：只要兩字串長度不同，程式在進入任何迴圈前就會立刻結束，完全省去後面建立字典與逐字計數的 $O(n)$ 開銷。
- **優化最佳情況（Best Case）**：雖然在最壞情況下（兩字串等長時），整體時間複雜度依然維持 $O(n)$，但這行判斷能讓長度不符的測資在常數時間內瞬間完成。
- **簡化後續迴圈設計**：一旦通過長度檢查，就能確保 `s` 與 `t` 絕對等長，後續若想將兩個 `for` 迴圈合併成單一索引迴圈（同時處理 `s[i]` 與 `t[i]`）也無須擔心索引越界。

## 先建立 `list` 再合併成 `string`

eg. 0271_Encode_and_Decode_Strings

Python 的字串是**不可變的 (Immutable)**。若用 `res += new_str` 反覆相加，每次都會在記憶體重新複製整段字串，時間複雜度為 $O(N^2)$；先 `list.append()` 再一次 `"".join()`，時間複雜度只需 **$O(N)$**。

eg. 0049_Group_Anagrams

需要把「本質相同、外觀不同」的元素歸成同一組時，不需要先排序整個 dict 再用第二層迴圈比對：
*  **設計共同 Key**：幫每個元素算出唯一特徵（如將字母排序 `"".join(sorted(s))`，或將 26 個小寫字母出現次數轉成 `tuple(count)`）。
*  **Dict Value 存 List 歸類**：單次遍歷直接 `groups[key].append(s)`，最後回傳 `list(groups.values())`。
*  **複雜度**：設共 $n$ 個字串、最長長度為 $k$，排序當 Key 的時間複雜度為 $O(n \cdot k \log k)$、空間為 $O(n \cdot k)$；改用長度 26 的計數 `tuple` 當 Key 可將時間降到 $O(n \cdot k)$。

## 用「找起點」將連續序列壓到 $O(n)$（`for` 包 `while` 為何不是 $O(n^2)$）
eg. 0128_Longest_Consecutive_Sequence
* **為什麼不能排序或找全局 `min` / `max`？**
    *   排序需要 $O(n \log n)$，違反題目 $O(n)$ 限制。
    *   未排序陣列中間可能有斷層（如 `[1, 100, 101, 102]`），只追蹤全局最小/最大會漏掉其他獨立區段；若用 `range(min, max + 1)` 遍歷，複雜度會變成數值跨度 $O(\max - \min)$，在 $-10^9 \sim 10^9$ 範圍下會爆掉。
* **核心思路：把陣列看成數線上的多座小島，只從「起點」往右數**
    1. 先用 `num_set = set(nums)` 去重，讓查詢「相鄰數字在不在」降到平均 $O(1)$。
    2. 逐一檢查局部鄰居：**只有 `num - 1 not in num_set` 時，`num` 才是該段的真正起點**（如 `{1, 2, 3, 4, 100, 200}` 中的 `1`、`100`、`200`）。
    3. 只有起點才啟動 `while num + length in num_set:` 一路往右延伸並更新 `longest = max(longest, length)`；中間元素（左鄰居存在）直接跳過。
* **關鍵盲點 1：為什麼 `for` 裡包 `while` 還是 $O(n)$？（相加而非相乘）**
    - for loop 對每一個數字都檢查一次是不是這一個連續數列的頭 -> O(n)
    - while loop 找每一個連續數列的第二個數到最後一個數 + 檢查尾巴不存在的數 -> O(n)
    - 因此總共是 O(n) + O(n) = O(n)
* **關鍵盲點 2：外層要遍歷 `num_set`，不要遍歷原陣列 `nums`**
    *   若 `nums` 有大量重複的起點（如 `[0, 0, ..., 0, 1, 2, ..., k]`），遍歷 `nums` 會對每個重複的 `0` 都重跑一次 `while`，退化成 $O(n^2)$；遍歷去重後的 `num_set` 才能保證每個起點只跑一次。