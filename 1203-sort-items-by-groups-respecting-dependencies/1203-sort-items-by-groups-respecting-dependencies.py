from collections import defaultdict, deque

class Solution:
    def sortItems(self, n: int, m: int, group: list[int], beforeItems: list[list[int]]) -> list[int]:
  
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        item_graph = [[] for _ in range(n)]
        item_indeg = [0] * n
        group_graph = [[] for _ in range(m)]
        group_indeg = [0] * m

        for i in range(n):
            for b in beforeItems[i]:
                item_graph[b].append(i)
                item_indeg[i] += 1
                if group[b] != group[i]:
                    group_graph[group[b]].append(group[i])
                    group_indeg[group[i]] += 1

        def topo(graph, indeg, size):
            q = deque(i for i in range(size) if indeg[i] == 0)
            order = []
            while q:
                u = q.popleft()
                order.append(u)
                for v in graph[u]:
                    indeg[v] -= 1
                    if indeg[v] == 0:
                        q.append(v)
            return order if len(order) == size else []

        item_order = topo(item_graph, item_indeg, n)
        group_order = topo(group_graph, group_indeg, m)

        if not item_order or not group_order:
            return []

        buckets = defaultdict(list)
        for item in item_order:
            buckets[group[item]].append(item)

        res = []
        for g in group_order:
            res.extend(buckets[g])
        return res