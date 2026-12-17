class Solution(object):
    def longestArithmetic(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        n = len(nums)
        diff = [nums[i + 1] - nums[i] for i in range(n - 1)]

        left = [1] * (n - 1)
        right = [1] * (n - 1)

        for i in range(1, n - 1):
            if diff[i] == diff[i - 1]:
                left[i] = left[i - 1] + 1

        for i in range(n - 3, -1, -1):
            if diff[i] == diff[i + 1]:
                right[i] = right[i + 1] + 1

        ans = min(n, max(left) + 2)

        for i in range(1, n - 1):
            total = nums[i + 1] - nums[i - 1]

            if total % 2 != 0:
                continue

            d = total // 2

            l = left[i - 2] if i >= 2 and diff[i - 2] == d else 0
            r = right[i + 1] if i + 1 < n - 1 and diff[i + 1] == d else 0

            ans = max(ans, l + r + 3)

        return ans        