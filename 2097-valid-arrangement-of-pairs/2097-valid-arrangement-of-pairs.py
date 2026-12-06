class Solution:
    def validArrangement(self, pairs: List[List[int]]) -> List[List[int]]:
        from collections import defaultdict
        adj = defaultdict(list)
        diff = defaultdict(int)
        for u, v in pairs:
            adj[u].append(v)
            diff[u] += 1
            diff[v] -= 1
        start = pairs[0][0]
        for node, d in diff.items():
            if d == 1:
                start = node
                break
        path = []
        stack = [start]
        while stack:
            u = stack[-1]
            if adj[u]:
                stack.append(adj[u].pop())
            else:
                path.append(stack.pop())
        path.reverse()
        return [[path[i], path[i + 1]] for i in range(len(path) - 1)]