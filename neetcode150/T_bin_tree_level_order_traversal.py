from typing import Optional
from T_invert_binary_tree import TreeNode, build_tree
from collections import deque

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> list[list[int]]:
        """
        BFS
        """
        if root == None:
            return []
    
        queue = deque([root])
        level_order = []
        while queue:
            size = len(queue)
            row = []
            for i in range(size):
                node = queue.popleft()
                if node:
                    row.append(node.val)
                    queue.append(node.left)
                    queue.append(node.right) 
            if len(row) > 0:
                level_order.append(row)
        return level_order

q = Solution()
root = [1,2,3,4,None,None,5]
root = build_tree(root)
print(q.levelOrder(root))