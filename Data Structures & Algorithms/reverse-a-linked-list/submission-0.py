# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if head is None or head.next is None:
            return head

        curr_node = head
        nodes = []
        
        while curr_node is not None:
            nodes.append(curr_node)
            curr_node = curr_node.next

        new_head = nodes.pop()
        curr_node = new_head

        while nodes:
            curr_node.next = nodes.pop()
            curr_node = curr_node.next
        
        curr_node.next = None
        
        return new_head
            