# 題目：206. Reverse Linked List（完整翻譯）
# 給你 head，也就是一個單向鏈結串列的第一個節點。
# 請把整個串列反轉，並回傳反轉後的串列（也就是反轉後的第一個節點）。
#
# 例子 1：head = [1,2,3,4,5] → [5,4,3,2,1]
# 例子 2：head = [1,2] → [2,1]
# 例子 3：head = [] → []
#
# 限制：
#   節點數量在 0 到 5000 之間（可能是 0 個，也就是空的）
#   -5000 <= Node.val <= 5000
#
# 進階：鏈結串列可以用迴圈反轉，也可以用遞迴反轉。你能兩種都寫出來嗎？
#
# 在下面寫你的思路：
# 弄一個 [] 然後記住每一個經過的數值直到 none 然後從最後數回去 並輸出


# LeetCode 網站上平台會先定義好 ListNode，本機要自己補，檔案才跑得起來
class ListNode(object):
    def __init__(self, val=0, next=None):
        self.val = val      # 這一站的數字
        self.next = next    # 指向下一站，None 代表後面沒有了


class Solution(object):
    def reverseList(self, head):
        prev = None               # 前一站，一開始沒有
        while head is not None:
            next_node = head.next      # B：把下一站抄下來
            head.next = prev      # A：這站的紙條改成指向前一站
            prev = head           # D：前一站更新成現在這站
            head = next_node           # C：走到抄下來的那一站
        return prev               # 反轉後的第一站
