from typing import Optional
from T_invert_binary_tree import TreeNode, build_tree, print_level_order, print_tree

class Solution:    
    def maxDepth(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        """
        Can run DFS again, but lets try running it iteratively
        """
        stack = [[root, 1]]
        depth = 0
        while stack:
            node, local_depth = stack.pop()
            if node:
                depth = max(depth, local_depth)
                stack.append([node.left, local_depth+1])
                stack.append([node.right, local_depth+1])
        return depth

root = [1,2,3,4,None,None,5]
root = build_tree(root)
print_tree(root)
q = Solution()
print(q.maxDepth(root))