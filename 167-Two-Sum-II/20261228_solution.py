# 題目：167. Two Sum II - Input Array Is Sorted（完整翻譯）
# 給你一個整數清單 numbers，編號從 1 開始算，而且已經由小到大排好（可能有重複的數字）。
# 請找出兩個數字，加起來剛好等於 target。
# 假設這兩個數字是 numbers[index1] 和 numbers[index2]，其中 1 <= index1 < index2 <= 清單長度。
# 回傳這兩個數字的編號 [index1, index2]，編號要各加 1（因為題目從 1 開始算）。
# 測資保證剛好只有一組答案。同一格不能用兩次。
# 你的解法只能使用固定大小的額外記憶體。
#
# 例子 1：numbers = [2,7,11,15], target = 9 → [1,2]
#   說明：2 + 7 = 9，所以 index1 = 1、index2 = 2，回傳 [1,2]
# 例子 2：numbers = [2,3,4], target = 6 → [1,3]
#   說明：2 + 4 = 6，所以 index1 = 1、index2 = 3，回傳 [1,3]
# 例子 3：numbers = [-1,0], target = -1 → [1,2]
#   說明：-1 + 0 = -1，所以 index1 = 1、index2 = 2，回傳 [1,2]
#
# 限制：
#   numbers 的長度在 2 到 3 * 10^4 之間
#   numbers[i] 在 -1000 到 1000 之間
#   numbers 由小到大排好（可能有重複的數字）
#   target 在 -1000 到 1000 之間
#   剛好只有一組答案
#
# 這題可以用的名字：
#   numbers        題目給的清單
#   target         要湊到的數字
#   numbers[0]     第一格（Python 從 0 開始數，題目從 1 開始數）
#   len(numbers)   總共有幾格
#
# 在下面用中文寫你的步驟：
# 在 numbers 中一個一個找 用 target - numbers 第一個數字 看有沒有 相對應的配到數字
# 沒有的話就找第二個數字
# 如果有的話就記下他的位數跟另一個的位數然後回傳

# 左手放第一格，右手放最後一格
# 當左手還在右手的左邊，就一直重複：
#     total 放進「左手那格的數字 + 右手那格的數字」
#     如果 total 等於 target：回傳兩隻手的編號（各加 1）
#     不然如果 total 太大：右手往左一格
#     不然（太小）：左手往右一格

class Solution(object):
    def twoSum(self, numbers, target):
        left = 0
        right = len(numbers)-1
        while left < right :
            total = numbers[left] + numbers[right]
            if total == target:
                return [left+1,right+1]
            elif total > target:
                right = right - 1
            else:
                left= left +1
