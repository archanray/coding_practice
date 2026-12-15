from typing import Optional
from collections import deque

# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
    
def build_tree(values: list) -> TreeNode | None:
    """Constructs a binary tree from a level-order list using None for missing nodes."""
    if not values or values[0] is None:
        return None
    root = TreeNode(values[0])
    queue = deque([root])
    i = 1
    n = len(values)
    while queue and i < n:
        node = queue.popleft()
        # Left child
        if i < n and values[i] is not None:
            node.left = TreeNode(values[i])
            queue.append(node.left)
        i += 1
        # Right child
        if i < n and values[i] is not None:
            node.right = TreeNode(values[i])
            queue.append(node.right)
        i += 1
    return root

def print_tree(root: TreeNode | None, prefix: str = "", is_left: bool = True) -> None:
    """Prints a readable branching view of the binary tree."""
    if root is None:
        print("(empty tree)")
        return
    if root.right:
        new_prefix = prefix + ("│   " if is_left else "    ")
        print_tree(root.right, new_prefix, False)
    connector = "└── " if is_left else "┌── "
    print(prefix + (connector if prefix else "") + str(root.val))
    if root.left:
        new_prefix = prefix + ("    " if is_left else "│   ")
        print_tree(root.left, new_prefix, True)

def print_level_order(root: TreeNode | None) -> None:
    """Prints each level of the tree on its own line."""
    if not root:
        print("[]")
        return
    queue = deque([root])
    level = 0
    while queue:
        size = len(queue)
        row = []
        for _ in range(size):
            node = queue.popleft()
            row.append(str(node.val) if node else "None")
            if node:
                queue.append(node.left)
                queue.append(node.right)
        # Trim trailing Nones for cleaner output
        while row and row[-1] == "None":
            row.pop()
        print(f"Level {level}: [{', '.join(row)}]")
        level += 1

class Solution:
    def swapRecursively(self, root):
        """
        this is DFS
        """
        
        if root == None:
            return root 
        dummy = root.left
        root.left = root.right
        root.right = dummy
        if root.left != None:
            self.swapRecursively(root.left)
        if root.right != None:
            self.swapRecursively(root.right)
        return root
        
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        root = self.swapRecursively(root)
        return root
if __name__ == "__main__":
    root = []
    root = build_tree(root)
    print_level_order(root)
    q = Solution()
    root = q.invertTree(root)
    print_level_order(root)