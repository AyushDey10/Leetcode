class Solution(object):
    def arrayChange(self, nums, operations):
        """
        :type nums: List[int]
        :type operations: List[List[int]]
        :rtype: List[int]
        """
        pos = {}

        for i, num in enumerate(nums):
            pos[num] = i

        for old, new in operations:
            idx = pos[old]
            nums[idx] = new

            pos[new] = idx
            del pos[old]

        return nums      