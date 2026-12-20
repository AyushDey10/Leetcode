class Solution(object):
    def subArrayRanges(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        n = len(nums)

        def sum_max():
            stack = []
            total = 0

            for i in range(n + 1):
                while stack and (i == n or nums[stack[-1]] < nums[i]):
                    j = stack.pop()
                    left = j - (stack[-1] if stack else -1)
                    right = i - j
                    total += nums[j] * left * right

                stack.append(i)

            return total

        def sum_min():
            stack = []
            total = 0

            for i in range(n + 1):
                while stack and (i == n or nums[stack[-1]] > nums[i]):
                    j = stack.pop()
                    left = j - (stack[-1] if stack else -1)
                    right = i - j
                    total += nums[j] * left * right

                stack.append(i)

            return total

        return sum_max() - sum_min()       