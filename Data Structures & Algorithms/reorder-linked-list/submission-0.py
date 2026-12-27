# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        """
        1. count the total number of nodes: O(n)
        2. separate the linked list into 2 parts. 
            the middle (if odd) belongs to the first part.
        3. reverse the second part: O(n)
        4. join them: O(n)
        """
        # (1)
        pointer = head
        count = 0
        while pointer:
            pointer = pointer.next
            count += 1
        print(count)

        # (2)
        half_id = (count + 1) // 2  # floor division, 1-based indexing
        head2 = head                # second part head
        count = 1
        while count != half_id:
            head2 = head2.next
            count += 1
        temp = head2                # temp = the end of head1
        head2 = head2.next
        temp.next = None
        
        # (3)
        prev = None
        curr = head2
        while curr:
            next_node = curr.next
            curr.next = prev
            prev = curr
            curr = next_node
        head2 = prev
        # head2 is now at the head of reversed second part

        # (4)
        head1 = head
        while head2 and head1 is not None:
            next_node1, next_node2 = head1.next, head2.next
            head1.next = head2
            head2.next = next_node1
            head1, head2 = next_node1, next_node2
        return
