class Solution(object):
    def maxProduct(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        nums.sort()
        limit = 100000

        largest_pair = max(
            abs(nums[0] * nums[1]),
            abs(nums[0] * nums[-1]),
            abs(nums[-1] * nums[-2])
        )

        ans = largest_pair * limit

        if len(nums) >= 4:
            original = max(
                nums[-1] * nums[-2] * nums[-3],
                nums[0] * nums[1] * nums[-1]
            )
            ans = max(ans, original)

        return ans