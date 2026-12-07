# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:

        prev = None
        curr = head

        while curr:
            nxt = curr.next
            # 2. Reverse the current node's pointer
            curr.next = prev
            # 3. Advance prev and curr one step forward
            prev = curr
            curr = nxt

        # prev is now the new head of the reversed list
        return prev

        