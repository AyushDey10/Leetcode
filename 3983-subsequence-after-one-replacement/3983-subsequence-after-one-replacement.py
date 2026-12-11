class Solution(object):
    def canMakeSubsequence(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: bool
        """
        n, m = len(s), len(t)

        left = [-1] * (n + 1)
        j = 0

        for i in range(n):
            while j < m and t[j] != s[i]:
                j += 1

            if j == m:
                left[i + 1] = m
                for k in range(i + 2, n + 1):
                    left[k] = m
                break

            left[i + 1] = j
            j += 1

        if left[n] != m:
            return True

        right = [-1] * (n + 1)
        right[n] = m
        j = m - 1

        for i in range(n - 1, -1, -1):
            while j >= 0 and t[j] != s[i]:
                j -= 1

            if j < 0:
                break

            right[i] = j
            j -= 1

        for i in range(n):
            if left[i] + 1 < right[i + 1]:
                return True

        return False