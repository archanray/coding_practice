from typing import Optional
from LL_reverse_linked_list import ListNode, makeLLfromList, printLL

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode()
        tail = dummy
        
        while list1 and list2:
            if list1.val <= list2.val:
                tail.next = list1
                list1 = list1.next
            else:
                tail.next = list2
                list2 = list2.next
            tail = tail.next
        if list1 is not None:
            tail.next = list1
        else:
            tail.next = list2
        return dummy.next
        
if __name__ == "__main__":
    q = Solution()
    list1 = [2,3]
    list2 = [1,4,5]
    list1 = makeLLfromList(list1)
    list2 = makeLLfromList(list2)
    print(f"--- printing original list1 ---")
    printLL(list1)
    print(f"--- printing original list2 ---")
    printLL(list2)
    print(f"--- printing outputs ---")
    printLL(q.mergeTwoLists(list1, list2))