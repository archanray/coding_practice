from typing import Optional
from LL_reverse_linked_list import ListNode, makeLLfromList, printLL

class Solution:
    def reverseLL(self, head):
        if head == None:
            return head
        
        prev = None
        dummy = None
        
        while head != None:
            dummy = head.next
            head.next = prev
            prev = head
            head = dummy
        return prev
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        """
        Idea: Go over once, reverse it. go from back and remove. again reverse it
        Total time: approx n+n+n = 3n
        """
        head = self.reverseLL(head)
        count = 0
        
        prev = None
        dummy = head
        
        # print("--- start of debug ---")
        while dummy != None and count < n:
            count += 1
            # print(f"count: {count}")
            # printLL(head)
            if count == n:
                if prev == None:
                    head = head.next
                else:
                    prev.next = dummy.next
            else:
                prev = dummy
                dummy = dummy.next
        
        head = self.reverseLL(head)
        return head

if __name__ == "__main__":
    q = Solution()
    list1 = [1,2]
    n = 2
    list1 = makeLLfromList(list1)
    printLL(q.removeNthFromEnd(list1, n))