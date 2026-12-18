from typing import List


class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)
        m = len(cost)
        prefix_nums = [0] * (n + 1)
        prefix_cost = [0] *  (m + 1)
        for i in range(1, n + 1):
            prefix_nums[i] = prefix_nums[i - 1] + nums[i - 1]
            prefix_cost[i] = prefix_cost[i - 1] + cost[i - 1]

        dp = [float('inf')] * (n + 1)
        dp[0] = 0
        for r in range(1, n + 1):
            for l in range(r - 1, -1, -1):
                cost_sub = prefix_nums[r] * (prefix_cost[r] - prefix_cost[l]) + k * (prefix_cost[n] - prefix_cost[l])
                dp[r] = min(dp[r], dp[l] + cost_sub)
        return dp[n]

obj = Solution()
nums = [3,1,4]
cost = [4,6,6]
k = 1
print(obj.minimumCost(nums, cost, k))
