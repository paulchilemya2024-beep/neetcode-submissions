class Solution:
    def numTrees(self, n: int) -> int:
    #[1,2,3,4]
        #numTree(4) = numTree(0) * numTree(3) + numTree(1) *numTree(2) + numTree[2] * numTree[1] + numTree[3]*numTree(0)

        dp = [0] *(n+1)
        dp[0] = 1
        dp[1] = 1

        for nodes in range(2, n+1):
            for root in range(1, nodes+1):
                left = dp[root-1]
                right = dp[nodes-root]
                dp[nodes] +=  left * right
        return dp[n]


        