from T_invert_binary_tree import TreeNode, build_tree, print_level_order

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        if root == None:
            return
        # so that p is always smaller than q
        if p.val > q.val:
            p, q = q, p
            
        LCA = None
        if root.val < p.val and root.val < q.val:
            LCA = self.lowestCommonAncestor(root.right, p, q)
        elif root.val > p.val and root.val > q.val:
            LCA = self.lowestCommonAncestor(root.left, p, q)
        else:
            return root
        return LCA
    
    def LCA_BST_iterative(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        if root == None:
            return
        # so that p is always smaller than q
        if p.val > q.val:
            p, q = q, p
            
        LCA = root
        while LCA:
            if LCA.val < p.val and LCA.val < q.val:
                LCA = LCA.right
            elif LCA.val > p.val and LCA.val > q.val:
                LCA = LCA.left
            else:
                return LCA
        return TreeNode()

S = Solution()
root = [5,3,8,1,4,7,9,None,2]
root = build_tree(root)
p = TreeNode()
p.val = 3
q = TreeNode()
q.val = 8
print_level_order(root)
print(S.lowestCommonAncestor(root, p, q).val)
print(S.LCA_BST_iterative(root, p, q).val)

root = [5,3,8,1,4,7,9,None,2]
root = build_tree(root)
p = TreeNode()
p.val = 3
q = TreeNode()
q.val = 4
print_level_order(root)
print(S.lowestCommonAncestor(root, p, q).val)
print(S.LCA_BST_iterative(root, p, q).val)