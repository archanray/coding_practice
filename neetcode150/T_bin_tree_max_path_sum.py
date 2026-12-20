from T_invert_binary_tree import TreeNode, build_tree
from collections import Optional

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        result = [root.val]

        def dfs(root):
            if not root:
                return 0

            left_max = dfs(root.left)
            right_max = dfs(root.right)
            left_max = max(left_max, 0)
            right_max = max(right_max, 0)

            result[0] = max(result[0], root.val + left_max + right_max)
            return root.val + max(left_max, right_max)
        dfs(root)
        return result[0]