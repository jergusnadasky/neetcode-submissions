# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        seen = set()
        cycle = False

        if head == None:
            return False

        currNode = head

        while currNode.next != None:
            
            if currNode not in seen:
                seen.add(currNode)
            elif currNode in seen:
                return True

            currNode = currNode.next
        
        return False