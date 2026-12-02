class Solution(object):
    def smallestStringWithSwaps(self, s, pairs):
        """
        :type s: str
        :type pairs: List[List[int]]
        :rtype: str
        """
        n = len(s)
        parent = list(range(n))
        rank = [0] * n

        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        def union(x, y):
            px = find(x)
            py = find(y)

            if px == py:
                return

            if rank[px] < rank[py]:
                parent[px] = py
            elif rank[px] > rank[py]:
                parent[py] = px
            else:
                parent[py] = px
                rank[px] += 1

        for a, b in pairs:
            union(a, b)

        groups = {}

        for i in range(n):
            root = find(i)
            if root not in groups:
                groups[root] = []
            groups[root].append(s[i])

        for root in groups:
            groups[root].sort(reverse=True)

        result = []

        for i in range(n):
            root = find(i)
            result.append(groups[root].pop())

        return "".join(result)        