# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
class Solution:
    def pairSum(self, head: ListNode | None) -> int:
        if not head or not head.next:
            return 0        
        stack=[]
        fast=head
        slow=head
        max_num=0
        while fast and fast.next:
            stack.append(slow.val)   
            slow=slow.next
            fast=fast.next.next
        while slow:   
            value= slow.val+ stack.pop()
            max_num=max(value,max_num)
            slow=slow.next
        return max_num