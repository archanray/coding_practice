from typing import Optional
from LL_reverse_linked_list import ListNode, makeLLfromList, printLL

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        """
        Floyd's algorithm: two pointer, 
        one slow and one fast they will meet if ran sufficient times
        since while in the cycle, the fast catches up the slow at a rate 
        of 1 step per step.
        """
        slowPtr = head
        fastPtr = head
        index = 1
        
        while slowPtr != None and fastPtr != None:
            slowPtr = slowPtr.next
            if fastPtr.next == None:
                return False
            else:
                fastPtr = fastPtr.next.next
            if slowPtr == fastPtr:
                return True
        return False