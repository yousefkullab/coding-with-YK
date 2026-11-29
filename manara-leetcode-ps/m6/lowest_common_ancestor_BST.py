# Understand 
# Input root on BST, q, p nodes
# Output LCA of q, p nodes

# Example 
# root = [6,2,8,0,4,7,9,null,null,3,5], q = 8, p = 2
# Output 6

# Use BST properties
# code
# Definition for a binary tree node.
class TreeNode:
    def __init__(self, x):
        self.val = x
        self.left = None
        self.right = None

class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        node = root
        while node:
            if p.val < node.val and q.val < node.val:
                node = node.left
            elif p.val > node.val and q.val > node.val:
                node = node.right
            else:
                return node

# Complexity Time O(h), Space O(1)
            