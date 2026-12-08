class Solution(object):
    def minimumAverageDifference(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        n = len(nums)
        total = sum(nums)
        left_sum = 0

        min_diff = float('inf')
        answer = 0

        for i in range(n):
            left_sum += nums[i]
            left_avg = left_sum // (i + 1)

            right_count = n - i - 1

            if right_count == 0:
                right_avg = 0
            else:
                right_avg = (total - left_sum) // right_count

            diff = abs(left_avg - right_avg)

            if diff < min_diff:
                min_diff = diff
                answer = i

        return answer        