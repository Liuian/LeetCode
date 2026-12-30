'''
Solution:
- 暴力解（Baseline）：兩層 for 迴圈枚舉所有組合，檢查兩數相加是否等於 target，時間複雜度為 O(n^2)。

- 原本的想法 1：單層 for 迴圈，每看到一個 num 就把 num 和 target - num 都放進 set，直到遇到重複元素。
  為何不行：
  1. 缺少索引：set 只存數值，找到配對後無法得知前面那個數字是第幾個（index）。
  2. 語意混淆造成誤判：把「看過的數字」和「還在等待的補數」混在同一個 set 裡。
     例如 nums = [2, 2], target = 6，第一輪塞入 {2, 4}，第二輪遇到 2 會誤以為配對成功，但 2 + 2 = 4 != 6。

- 原本的想法 2：把 tuple (target - num, i) 放進 set，直到後面的 num 命中 set 裡的 target - num。
  為何不行：
  set 的 O(1) 雜湊查詢是對「整個 tuple」一起做 hash，無法只拿 num 去比對第一個欄位。
  因為不知道前一個元素的索引 i 是多少，若硬要逐一掃描 set 比對第一個欄位，時間複雜度又會退回 O(n^2)。

- 最終解法（Hash Map / dict）：
  以空間換取時間（Space-Time Tradeoff），將 set 改為 dict，分離「要查詢的對象」與「附帶資料」：
  Key 存補數 (target - nums[i])，Value 存對應索引 i。
  單次遍歷陣列，每次「先查再存」：
  1. 若 nums[i] in seen，代表先前已有人在等它，直接回傳 [seen[nums[i]], i]。
  2. 否則存入 seen[target - nums[i]] = i。
  （「先查再存」可避免元素自己配對到自己，例如 nums = [3, 2, 4], target = 6 時，第一個 3 不會配到自己。）

Time Complexity: O(n)
  只需單層 for 迴圈遍歷 nums 最多 n 次；每次 dict 的查詢（in）與寫入在平均情況下皆為 O(1)
  （最壞情況因雜湊碰撞退化，但實務上極罕見）。整體時間複雜度為 O(n)。

Space Complexity: O(n)
  最壞情況下（答案在最後一對或掃到末尾才命中），dict seen 最多會存入 n - 1（即 O(n) 量級）組鍵值對。
'''
class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        seen = {}
        for i in range(len(nums)):
            if nums[i] in seen:
                return [seen[nums[i]], i]
            else:
                seen[target - nums[i]] = i

if __name__ == "__main__":
    nums = [2, 7, 11, 15]
    target = 9
    solution = Solution()
    result = solution.twoSum(nums, target)
    print(result)  # Output: [0, 1]