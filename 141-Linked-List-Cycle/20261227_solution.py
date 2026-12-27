# 題目：141. Linked List Cycle（完整翻譯）
# 給你 head，也就是一個鏈結串列的第一個節點，判斷這個串列裡有沒有環。
#
# 如果串列中有某個節點，一直沿著 next 往下走還能再次走到它，就代表有環。
# 題目內部用 pos 表示「最後一個節點的 next 接到第幾個節點」（從 0 開始數）。
# 注意：pos 不會當成參數傳給你。
#
# 有環回傳 True，否則回傳 False。
#
# 例子 1：head = [3,2,0,-4], pos = 1 → True
#   說明：有環，最後一個節點接回編號 1 的節點
# 例子 2：head = [1,2], pos = 0 → True
#   說明：有環，最後一個節點接回編號 0 的節點
# 例子 3：head = [1], pos = -1 → False
#   說明：沒有環
#
# 限制：
#   節點數量在 0 到 10^4 之間（可能是 0 個，也就是空的）
#   -10^5 <= Node.val <= 10^5
#   pos 是 -1，或串列中有效的編號
#
# 進階：你能只用 O(1)（固定大小）的記憶體解出來嗎？
#
# 在下面寫你的思路：
# 1. 如果這一站過去有過相同的內容，回傳 True
# 2. 如果不是，就先往後走，再記住現在的數值跟數字
# 3. 一直重複到None，回傳 False


# LeetCode 網站上平台會先定義好 ListNode，本機要自己補，檔案才跑得起來
class ListNode(object):
    def __init__(self, x):
        self.val = x        # 這一節的數字
        self.next = None    # 指向下一節，None 代表後面沒有了


class Solution(object):
    def hasCycle(self, head):
        visited = set()              # 籃子：放走過的站
        while head is not None:
            if head in visited:   # 空格 2：217 這裡寫 num，這題手上拿的是什麼？
                return True       # 空格 3：對照 217
            visited.add(head)
            head = head.next
        return False               # 空格 6：對照 217
