# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def generateTrees(self, n: int) -> list[TreeNode | None]:
        memo: dict[tuple(int, int),list[TreeNoode|None]] = {}
        
        def build(start:int, end:int) -> List[TreeNode|None]:
            if start > end:
                return [None]
            if (start, end) in memo:
                return memo[(start, end)]
            trees:List[TreeNode|None] = []
            for val in range(start, end+1):
                left_trees = build(start,val-1)
                right_trees = build(val+1,end)

                for left in left_trees:
                    for right in right_trees:
                        trees.append(TreeNode(val,left,right))
            memo[(start, end)] = trees
            return trees
        return build(1,n)
            
            

        