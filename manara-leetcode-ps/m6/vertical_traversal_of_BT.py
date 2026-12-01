# Understand 
# Input root of binary tree, root of tree is (0,0)
# Output vertical order traversal

# Example
# root = [3,9,20,null,null,15,7]
# Output: [[9],[3,15],[20],[7]]

# Use BFS to visit every node level by level

# code
# Definition for a binary tree node.
from collections import deque
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def verticalTraversal(self, root: TreeNode | None) -> list[list[int]]:
        def bfs(root):
            if root is None:
                return 
            queue = deque([(root, 0, 0)])
            res = {}
            while queue:
                node, row, col= queue.popleft()
                res.setdefault(col, []).append((row, node.val))
                if node.left:
                    queue.append((node.left,row+1,col-1 ))
                if node.right:
                    queue.append((node.right,row+1,col+1))
            return [
                    [item[1] for item in sorted(res[k])]
                    for k in sorted(res.keys())
                    ]
        return bfs(root)
             
# Complexity Time O(n logn), Space O(n)
