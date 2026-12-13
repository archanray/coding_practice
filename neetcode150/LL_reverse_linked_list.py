from typing import Optional

# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def makeLLfromList(listvals: list[int]) -> ListNode:
    head = ListNode(val = None, next= None)
    temp = head
    for i in range(len(listvals)):
        temp.val = listvals[i]
        if i == len(listvals)-1:
            continue
        newNode = ListNode(val = None, next= None)
        temp.next = newNode
        temp = newNode
    return head

def printLL(head: Optional[ListNode]):
    if head == None:
        return
    temp = head
    while temp.next != None:
        print(temp.val)
        temp = temp.next
    if temp.next == None:
        if not temp.val == None:
            print(temp.val)
    return

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        """
        From head to tail, use a third pointer, and remove the to to it
        add to to the correct node and set to to None if head.
        """
        current = head
        previous = None
        while current is not None:
            next_node = current.next
            current.next = previous
            previous = current
            current = next_node
        return previous

if __name__ == "__main__":
    q = Solution()
    head_list = [0,1,2,3]
    head = makeLLfromList(head_list)
    print(f"--- printing original ---")
    printLL(head)
    print(f"--- printing outputs ---")
    printLL(q.reverseList(head))