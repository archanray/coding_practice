from T_invert_binary_tree import TreeNode
from collections import Optional

class Codec:
    # Encodes a tree to a single string.
    def __init__(self):
        self.null = "#"

    def serialize(self, root: Optional[TreeNode]) -> str:
        out = []
        def dfs(node):
            if not node:
                out.append(self.null)
                return
            out.append(str(node.val))
            dfs(node.left)
            dfs(node.right)
        dfs(root)
        return ",".join(out)
        
    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:
        node_vals = iter(data.split(","))
        def dfs():
            val = next(node_vals)
            if val == self.null:
                return None
            node = TreeNode(int(val))
            node.left = dfs()
            node.right = dfs()
            return node
        return dfs()