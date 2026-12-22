class Solution(object):
    def minDeletion(self, s, k):
        """
        :type s: str
        :type k: int
        :rtype: int
        """
        freq = {}
        for ch in s:
            freq[ch] = freq.get(ch, 0) + 1

        counts = sorted(freq.values())

        return sum(counts[:max(0, len(counts) - k)])        