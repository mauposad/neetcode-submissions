# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        stack = [root]
        
        while stack:
            node = stack.pop()
            print(node.val)
            print(f"node left, {node.left.val}")
            print(f"node right, {node.right.val}")
            if node.right: stack.append(node.right)
            if node.left: stack.append(node.left)



