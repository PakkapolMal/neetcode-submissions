# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        # return early if either is None
        if list1 is None:
            return list2
        if list2 is None:
            return list1
        
        if list1.val > list2.val:   # list1 head should be <= list2 head
            list1, list2 = list2, list1
        head1, head2 = list1, list2
        
        while head1 is not None and head2 is not None:
            # insert head2 to head1 if head1.val <= head2.val <= head1.next.val
            next1_val = head1.next.val if head1.next is not None else float('inf')
            if head1.val <= head2.val <= next1_val:
                next1 = head1.next
                next2 = head2.next
                head1.next = head2
                head2.next = next1
                head2 = next2       # move head2
            head1 = head1.next      # move head1
        return list1