'''
Solution:
- 題目限制與方向：
  必須在 O(n) 時間內完成，因此不能先排序（O(n log n)）。
  但 O(n) 不代表「只能寫一個 for 迴圈」，重點是每個元素在整個執行過程中只被走訪常數次。

- 原本的想法與卡關／除錯歷程：
  1. 原本以為只能用單層 for 迴圈，並用 tmp / start 記錄全局最大或最小值。
     為何不行：
     - 未排序陣列中間有斷層（例如 [1, 100, 101, 102]），只看全局最小/最大看不到其他更長的區段。
     - 數值範圍到 -10^9 ~ 10^9，若改走 range(min, max + 1) 會變成 O(max - min)，時間與空間都會爆掉。
  2. 初版草稿的 3 個問題：
     - start = num_set[1]：set 沒有順序與索引，會報 TypeError: 'set' object is not subscriptable。
     - if start > num: 邏輯只追蹤全局更小值，漏掉後面其他區段；且在 while 中做 start += 1 會讓 start 變成該段結尾，後續又重複踩進中間元素。
     - longest = (longest, length)：漏寫 max()，結果變成巢狀 tuple 而非 int。

- 最終解法（Hash Set + 只從每段「起點」往右延伸）：
  1. 先用 num_set = set(nums) 去重，讓單次查詢平均為 O(1)。
  2. 外層遍歷 num_set（注意不要遍歷原陣列 nums，避免重複起點重複觸發 while 退化成 O(n^2)）。
  3. 用守門員 if num - 1 not in num_set: 判斷 num 是否為該段連續序列的真正起點。
  4. 只有起點才設 length = 1，並用 while num + length in num_set: 往右延伸計數，最後更新 longest = max(longest, length)。
  （空陣列 [] 時迴圈不執行，直接回傳 0。）

- 關鍵觀念：為何 while 放在 for 裡面還是 O(n)？
  - for loop 對每一個數字都檢查一次是不是這一個連續數列的頭 -> O(n)
  - while loop 找每一個連續數列的第二個數到最後一個數 + 檢查尾巴不存在的數 -> O(n)
  - 因此總共是 O(n) + O(n) = O(n)

Time Complexity: O(n)
  - 建立 set(nums) 需 O(n)。
  - 設去重後集合大小為 |S| <= n：外層 for 執行 |S| 次（每次 1 次 O(1) 查詢），
    內層 while 整個執行過程中條件總共只檢查 |S| 次（每次 1 次 O(1) 查詢）。
  - 在 set 雜湊查詢平均 O(1) 的前提下，整體時間複雜度為 O(n)（極端雜湊碰撞最壞 O(n^2)，實務上極罕見）。

Space Complexity: O(n)
  最壞情況下所有元素皆不重複，num_set 需儲存 n 個整數，額外空間為 O(n)。
'''


class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        num_set = set(nums)
        max_length = 0

        for num in num_set:
            if num - 1 not in num_set:
                length = 1
                while num + length in num_set:
                    length += 1
                max_length = max(length, max_length)

        return max_length
                


if __name__ == "__main__":
    nums = [100, 4, 200, 1, 3, 2]
    solution = Solution()
    result = solution.longestConsecutive(nums)
    print(result)  # Output: 4