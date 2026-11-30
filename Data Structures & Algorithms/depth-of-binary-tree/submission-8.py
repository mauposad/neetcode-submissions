# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        stack = [root]
        md = 0
        while stack:
            node = stack.pop()
            print(node.val)
            if node.left: stack.append(node.left)
            if node.right: stack.append(node.right)
            md+=1
        return md




