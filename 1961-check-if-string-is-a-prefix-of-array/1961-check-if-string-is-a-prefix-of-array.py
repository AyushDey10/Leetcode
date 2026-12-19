class Solution(object):
    def isPrefixString(self, s, words):
        """
        :type s: str
        :type words: List[str]
        :rtype: bool
        """
        current = ""

        for word in words:
            current += word

            if current == s:
                return True

            if len(current) >= len(s):
                return False

        return False