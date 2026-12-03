# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def hasPathSum(self, root: TreeNode | None, targetSum: int) -> bool:
        if not root:
            return False
        stack: list[tuple[TreeNode,int]] = [(root,targetSum)]

        while stack:
            node, remaining = stack.pop()
            if not node.left and not node.right and remaining == node.val:
                return True
            next_remaining = remaining - node.val
            if node.right:
                stack.append((node.right, next_remaining))
            if node.left:
                stack.append((node.left, next_remaining))
        return False
        


        