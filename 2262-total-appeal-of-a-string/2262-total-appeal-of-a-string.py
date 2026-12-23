class Solution(object):
    def appealSum(self, s):
        """
        :type s: str
        :rtype: int
        """
        last = [-1] * 26
        total = 0
        result = 0

        for i, ch in enumerate(s):
            idx = ord(ch) - ord('a')
            total += i - last[idx]
            result += total
            last[idx] = i

        return result      