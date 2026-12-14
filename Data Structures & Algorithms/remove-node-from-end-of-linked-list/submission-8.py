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
        # use a dummynode to keep reference to head
        dummyNode = ListNode(0, head)

        # use a right pointer to find length of list
        right = head
        list_length = 0

        # initialize a left pointer to the dummynode
        left = dummyNode

        # find length of list
        while (right):
            list_length += 1
            right = right.next

        # find index of targetNode to remove
        targetNode = list_length - n

        # set our currentIndex, used to iterate the left pointer forward
        currentIndex = -1
        # move left pointer forward until it is at position target_node - 1
        while (currentIndex < targetNode - 1):
            currentIndex += 1
            left = left.next
        
        # we have left at position targetNode - 1, set current next value to next.next
        # (essentially we skip the node we want to remove)
        left.next = left.next.next

        # return new head (since we had a clean reference to the head)
        return dummyNode.next

        
        