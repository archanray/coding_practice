from typing import Optional
from collections import deque
from T_invert_binary_tree import TreeNode, build_tree, print_level_order, print_tree

class Solution:
    def dfs(self, root):
        if root == None:
            return 0
        left = self.dfs(root.left)
        right = self.dfs(root.right)
        self.diameter = max(self.diameter, left + right)
        return 1 + max(left, right)
        
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        """
        sum of max left height and max right height
        has to be DFS, trying recursively again
        """
        self.diameter = 0
        self.dfs(root)
        return self.diameter

q = Solution()
root = [1,None,2,3,4,5]
root = build_tree(root)
print_level_order(root)
print(q.diameterOfBinaryTree(root))