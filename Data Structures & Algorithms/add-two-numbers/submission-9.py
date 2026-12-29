# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        """ num1 and num2 represent the current node values of l1 and l2
        if l1 or l2 is already None but the other is not, the None is 0
        the sum linked list is l1, so that space complexity is O(1)
        num1 = num1 + num2 + c; c is the carry = (prev1 + prev2) // 10
        then move curr1 and curr2 -> loop until l1 and l2 are None 
        return head1 """
        head1 = l1
        while l1 is not None or l2 is not None:
            num1 = l1.val if l1 else 0  # prevent error when l1 is None
            num2 = l2.val if l2 else 0
            sum_num = num1 + num2
            c = sum_num // 10           # the carry digit will be added to l2.next.val
            l1.val = sum_num % 10
            if not l2.next and c:       # if l2 already ends but remaining c not
                l2.next = ListNode()
            if c:
                l2.next.val += c      
            if not l1.next and l2.next:      # if l1 already ends but l2 not
                l1.next = ListNode()
            elif not l2.next and (l1.next or c):    # if l2 already ends but l1 not
                l2.next = ListNode()
            l1 = l1.next
            l2 = l2.next
        return head1