class Solution(object):
    def sortItems(self, n, m, group, beforeItems):
        """
        :type n: int
        :type m: int
        :type group: List[int]
        :type beforeItems: List[List[int]]
        :rtype: List[int]
        """
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1
                
        item_graph = [[] for _ in range(n)]
        group_graph = [[] for _ in range(m)]

        item_indegree = [0] * n
        group_indegree = [0] * m

        for i in range(n):
            for prev in beforeItems[i]:
                item_graph[prev].append(i)
                item_indegree[i] += 1

                if group[prev] != group[i]:
                    group_graph[group[prev]].append(group[i])
                    group_indegree[group[i]] += 1

        def topo_sort(graph, indegree, nodes):
            queue = []

            for node in nodes:
                if indegree[node] == 0:
                    queue.append(node)

            result = []
            front = 0

            while front < len(queue):
                node = queue[front]
                front += 1
                result.append(node)

                for neighbor in graph[node]:
                    indegree[neighbor] -= 1

                    if indegree[neighbor] == 0:
                        queue.append(neighbor)

            return result if len(result) == len(nodes) else []

        group_order = topo_sort(
            group_graph, group_indegree, range(m)
        )

        if not group_order:
            return []

        item_order = topo_sort(
            item_graph, item_indegree, range(n)
        )

        if not item_order:
            return []

        grouped_items = [[] for _ in range(m)]

        for item in item_order:
            grouped_items[group[item]].append(item)

        result = []

        for g in group_order:
            result.extend(grouped_items[g])

        return result       