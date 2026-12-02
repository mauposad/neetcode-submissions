# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
# is it faster to use global or nonlocal res variable?
class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        self.res = 0

        def dfs(curr): # returns current height of tree
            if not curr:
                return 0

            left = dfs(curr.left) #dfs search
            right = dfs(curr.right) # dfs search

            self.res = max(self.res, left+right) #computes diameter
            # computes by checking curr diam against computed diameter at current node
            return 1 + max(left, right) # computes height of tree
        
        dfs(root)
        return self.res