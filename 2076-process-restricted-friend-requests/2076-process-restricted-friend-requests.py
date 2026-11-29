class Solution(object):
    def friendRequests(self, n, restrictions, requests):
        """
        :type n: int
        :type restrictions: List[List[int]]
        :type requests: List[List[int]]
        :rtype: List[bool]
        """
        parent = list(range(n))
        rank = [0] * n

        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        def union(x, y):
            x = find(x)
            y = find(y)

            if x == y:
                return

            if rank[x] < rank[y]:
                x, y = y, x

            parent[y] = x

            if rank[x] == rank[y]:
                rank[x] += 1

        result = []

        for u, v in requests:
            ru = find(u)
            rv = find(v)

            if ru == rv:
                result.append(True)
                continue

            allowed = True

            for x, y in restrictions:
                rx = find(x)
                ry = find(y)

                if (ru == rx and rv == ry) or (ru == ry and rv == rx):
                    allowed = False
                    break

            if allowed:
                union(ru, rv)

            result.append(allowed)

        return result