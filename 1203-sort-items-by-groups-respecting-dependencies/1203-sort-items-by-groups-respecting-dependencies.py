class Solution:
    def sortItems(self, n: int, m: int, group: List[int], beforeItems: List[List[int]]) -> List[int]:
        from collections import defaultdict, deque
        group = group[:]
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1
        item_adj = [[] for _ in range(n)]
        item_in = [0] * n
        group_adj = [set() for _ in range(m)]
        group_in = [0] * m
        for i in range(n):
            for b in beforeItems[i]:
                item_adj[b].append(i)
                item_in[i] += 1
                if group[b] != group[i] and group[i] not in group_adj[group[b]]:
                    group_adj[group[b]].add(group[i])
                    group_in[group[i]] += 1

        def topo(count, adj, indeg):
            q = deque(i for i in range(count) if indeg[i] == 0)
            order = []
            while q:
                u = q.popleft()
                order.append(u)
                for v in adj[u]:
                    indeg[v] -= 1
                    if indeg[v] == 0:
                        q.append(v)
            return order if len(order) == count else []

        item_order = topo(n, item_adj, item_in)
        group_order = topo(m, group_adj, group_in)
        if not item_order or not group_order:
            return []
        members = defaultdict(list)
        for i in item_order:
            members[group[i]].append(i)
        res = []
        for g in group_order:
            res.extend(members[g])
        return res