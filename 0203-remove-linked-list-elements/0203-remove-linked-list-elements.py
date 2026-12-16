# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeElements(self, head: ListNode | None, val: int) -> ListNode | None:
        res= ListNode(0)
        temp = res
        res.next = head
        c = head
        while c:
            if c.val == val:
                while c and c.val == val:
                    c = c.next
                temp.next = c
            if c:
                temp = temp.next
                c = c.next
        return res.next



        