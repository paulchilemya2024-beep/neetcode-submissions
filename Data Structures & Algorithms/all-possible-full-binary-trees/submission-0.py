# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def allPossibleFBT(self, n: int) -> list[TreeNode | None]:
        if n % 2 == 0:
            return []
        memo: dict[int, list[TreeNode | None]] = {1 : [TreeNode(0)]}
        
        def build(nodes: int) -> list[TreeNode | None]:
            if nodes in memo:
                return memo[nodes]
            if nodes % 2 == 0:
                return []
            trees: list[TreeNode | None] = []
            remaining = nodes - 1

            for left_nodes in range(1, remaining,2):
                right_nodes = remaining - left_nodes
                for left_sub in build(left_nodes):
                    for right_sub in build(right_nodes):
                        trees.append(TreeNode(0, left_sub, right_sub))
            memo[nodes] = trees
            return trees
        return build(n)

