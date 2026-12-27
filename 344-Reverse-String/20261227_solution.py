# 題目：344. Reverse String（完整翻譯）
# 寫一個函式，把字串反轉。輸入的字串是以字元清單 s 的形式給你。
# 你必須直接在原本的清單上修改（in-place），只能使用 O(1)（固定大小）的額外記憶體。
#
# 例子 1：s = ["h","e","l","l","o"] → ["o","l","l","e","h"]
# 例子 2：s = ["H","a","n","n","a","h"] → ["h","a","n","n","a","H"]
#
# 限制：
#   s 的長度在 1 到 10^5 之間
#   s[i] 是可印出的 ASCII 字元（英文字母、數字、常見符號）
#
# 這題可以用的名字：
#   s        題目給的清單
#   s[0]     第一格（從 0 開始數）
#   len(s)   總共有幾格
#
# 在下面用中文寫你的步驟：
# 第一個一路搬到最右邊 右邊數過來 1+1 搬到最左邊 左邊數過來 1+1 搬到右邊 1+2


class Solution(object):
    def reverseString(self, s):
        # 不用 return，直接把 s 改好就可以
        left = 0
        right = len(s)-1
        while left < right :
            temp = s[left]
            s[left] = s[right]
            s[right] = temp
            left += 1
            right -= 1
