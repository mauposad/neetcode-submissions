# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        
        def height(curr): #returning if balanced st & height
            if not curr:
                return [True, 0]
            
            left = height(curr.left)
            right = height(curr.right)

            # left & right balanced + if current tree is balanced
            balanced = (left[0] and right[0] and abs(left[1] - right[1]) <= 1)
    

            return [balanced, 1 + max(left[1], right[1])]
        
        res = height(root)
        return res[0]