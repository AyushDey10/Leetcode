class Solution(object):
    def minimumCost(self, nums, cost, k):
        """
        :type nums: List[int]
        :type cost: List[int]
        :type k: int
        :rtype: int
        """
        n = len(nums)

        prefix_nums = [0] * n
        prefix_cost = [0] * n

        prefix_nums[0] = nums[0]
        prefix_cost[0] = cost[0]

        for i in range(1, n):
            prefix_nums[i] = prefix_nums[i - 1] + nums[i]
            prefix_cost[i] = prefix_cost[i - 1] + cost[i]

        total_cost = prefix_cost[-1]
        dp = [float('inf')] * n

        for r in range(n):
            for l in range(r + 1):
                previous = 0 if l == 0 else dp[l - 1]

                segment_cost = prefix_cost[r]
                if l > 0:
                    segment_cost -= prefix_cost[l - 1]

                extra = 0
                if l > 0:
                    extra = k * (total_cost - prefix_cost[l - 1])

                current = previous + prefix_nums[r] * segment_cost + extra
                dp[r] = min(dp[r], current)

        return dp[n - 1] + k * total_cost        