class Solution(object):
    def replaceDigits(self, s):
        """
        :type s: str
        :rtype: str
        """
        chars = list(s)

        for i in range(1, len(chars), 2):
            shift = int(chars[i])
            chars[i] = chr(ord(chars[i - 1]) + shift)

        return "".join(chars)