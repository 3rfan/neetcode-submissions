# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

# Goal: remove the nth node from the end of the singly-linked list, given an integer n
# 
# Questions:
# - is input validation needed? -> no
# 
# Initial plan:
# - use pointers
# - one pointer to find the length of the list
# - node to remove shall be at position (length of list - 1 - n)
# - another pointer to go to targetposition - 1, and we need to set it to the next node
# - Time: O(n)
# - Space: O(1)

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        dummyNode = ListNode(0, head)
        right = head
        list_length = 0
        left = dummyNode

        while (right):
            list_length += 1
            right = right.next

        targetNode = list_length - n

        currentIndex = -1

        while (currentIndex < targetNode - 1):
            currentIndex += 1
            left = left.next
        
        # we have left at position targetNode - 1
        left.next = left.next.next

        # return new head
        return dummyNode.next

        
        