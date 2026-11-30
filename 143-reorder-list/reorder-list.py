# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reorderList(self, head: ListNode | None) -> None:
        """
        Do not return anything, modify head in-place instead.
        """
        slow, fast = head, head
        while fast.next and fast.next.next:
            slow = slow.next
            fast = fast.next.next
        
        second_half = slow.next
        slow.next = None  # Split the list
        
        # 2. Reverse the Second Half
        prev, curr = None, second_half
        while curr:
            next_temp = curr.next
            curr.next = prev
            prev = curr
            curr = next_temp
        second_half_reversed = prev
        
        # 3. Weave (Merge) the two halves
        first_half = head
        second_half = second_half_reversed
        
        while second_half:
            # Save next pointers
            temp1 = first_half.next
            temp2 = second_half.next
            
            # Weave
            first_half.next = second_half
            second_half.next = temp1
            
            # Advance
            first_half = temp1
            second_half = temp2