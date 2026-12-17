from typing import Optional
from T_invert_binary_tree import TreeNode, build_tree
from collections import deque

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> list[int]:
        """
        again a BFS since I have to do a level order
        """
        # if root == None:
        #     return []
        
        RSV = []
        q = deque([root])
        level_order = []
        while q:
            size = len(q)
            curr_level = []
            for i in range(size):
                node = q.popleft()
                if node:
                    curr_level.append(node.val)
                    q.append(node.left)
                    q.append(node.right)
                else:
                    pass
            if len(curr_level) > 0:
                RSV.append(curr_level[-1])
        return RSV

q = Solution()
null = None
root = []
root = build_tree(root)
print(q.rightSideView(root))