class Solution(object):
    def possiblyEquals(self, s1, s2):
        """
        :type s1: str
        :type s2: str
        :rtype: bool
        """
        n, m = len(s1), len(s2)
        memo = {}

        def dfs(i, j, diff):
            key = (i, j, diff)
            if key in memo:
                return memo[key]

            if i == n and j == m:
                return diff == 0

            if i < n and s1[i].isdigit():
                num = 0
                for x in range(i, min(n, i + 3)):
                    if not s1[x].isdigit():
                        break
                    num = num * 10 + int(s1[x])
                    if dfs(x + 1, j, diff + num):
                        memo[key] = True
                        return True

            if j < m and s2[j].isdigit():
                num = 0
                for x in range(j, min(m, j + 3)):
                    if not s2[x].isdigit():
                        break
                    num = num * 10 + int(s2[x])
                    if dfs(i, x + 1, diff - num):
                        memo[key] = True
                        return True

            if diff > 0:
                if j < m and s2[j].isalpha() and dfs(i, j + 1, diff - 1):
                    memo[key] = True
                    return True

            elif diff < 0:
                if i < n and s1[i].isalpha() and dfs(i + 1, j, diff + 1):
                    memo[key] = True
                    return True

            elif i < n and j < m:
                if s1[i].isalpha() and s2[j].isalpha() and s1[i] == s2[j]:
                    if dfs(i + 1, j + 1, 0):
                        memo[key] = True
                        return True

            memo[key] = False
            return False

        return dfs(0, 0, 0)   