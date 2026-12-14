from typing import Optional
from LL_reverse_linked_list import ListNode, makeLLfromList, printLL
import sys

class Solution:
    def sortedMerge(self, left, right):
        dummy = ListNode()
        tail = dummy
        count = 0
        while left and right:
            if left.val <= right.val:
                tail.next = left
                left = left.next
            else:
                tail.next = right
                right = right.next
            tail = tail.next
            
        if left is not None:
            tail.next = left
        else:
            tail.next = right
        return dummy.next
    
    def mergeKLists(self, lists: list[Optional[ListNode]]) -> Optional[ListNode]:
        """
        basically merge operation of merge sort
        O(n) time to merge. need to happen log(k) times
        """
        while len(lists) > 1:
            dummy = []
            print("list length:", len(lists))
            for i in range(0, len(lists), 2):
                if i+1 == len(lists):
                    continue
                dummy.append(self.sortedMerge(lists[i], lists[i+1]))
            if len(lists) % 2 != 0:
                dummy.append(lists[-1])
            lists = dummy
        if len(lists) == 0:
            return None
        return lists[-1]

if __name__ == "__main__":
    q = Solution()
    lists = []
    for i in range(len(lists)):
        lists[i] = makeLLfromList(lists[i])
    printLL(q.mergeKLists(lists))