from typing import Optional
from LL_reverse_linked_list import ListNode, makeLLfromList, printLL

class Solution:
    def printLL(self, head: Optional[ListNode]):
        temp = head
        while temp.next != None:
            print(temp.val)
            temp = temp.next
        if temp.next == None:
            if not temp.val == None:
                print(temp.val)
        return
    
    def reverse_list(self, head):
        previous, current = None, head
        
        while current:
            next_node = current.next
            current.next = previous
            previous = current
            current = next_node
        return previous
    
    def interleave_list(self, list1, list2):
        res = list1
        while list2:
            dummy1 = list1.next
            dummy2 = list2.next
            list1.next = list2
            list2.next = dummy1
            
            list1 = dummy1
            list2 = dummy2
        
        self.printLL(res)
        
        return None
    
    def reorderList(self, head: Optional[ListNode]) -> None:
        if head.next == None:
            self.printLL(head)
            return
        
        start = head
        midpoint = 0
        
        while start.next != None:
            midpoint += 1
            start = start.next
        midpoint = midpoint // 2 if midpoint % 2 != 0 else midpoint // 2 - 1
        
        tail = head
        
        for i in range(midpoint+1):
            tail = tail.next
        
        dummy = tail
        tail = tail.next
        dummy.next = None
        
        # at this point we have two lists head and tail. reverse tail then.
        tail = self.reverse_list(tail)
        
        # interleave
        self.interleave_list(head, tail)
        

if __name__ == "__main__":
    q = Solution()
    list1 = [1]
    list1 = makeLLfromList(list1)
    print(f"--- printing outputs ---")
    q.reorderList(list1)