# 題目：2351. First Letter to Appear Twice（完整翻譯）
# 給你一個只有小寫英文字母的字串 s，回傳第一個「出現兩次」的字母。
#
# 注意：
#   如果字母 a 的第二次出現，比字母 b 的第二次出現還早，就算 a 比 b 先出現兩次。
#   s 裡面一定至少有一個字母出現兩次。
#
# 例子 1：s = "abccbaacz" → "c"
#   說明："a" 出現在編號 0、5、6
#         "b" 出現在編號 1、4
#         "c" 出現在編號 2、3、7
#         "z" 出現在編號 8
#         所有字母裡，"c" 第二次出現的編號最小，所以 "c" 是第一個出現兩次的字母
# 例子 2：s = "abcdd" → "d"
#   說明：只有 "d" 出現兩次，所以回傳 "d"
#
# 限制：
#   s 的長度在 2 到 100 之間
#   s 只有小寫英文字母
#   s 至少有一個重複的字母
#
# 進階題：這題沒有
#
# 這題可以用的名字：
#   s        題目給的字串
#
# 在下面用中文寫你的步驟：
#


class Solution(object):
    def repeatedCharacter(self, s):
        count = {}
        for letter in s:
            if letter in count:
                return letter
            else:
                count[letter] = 1
