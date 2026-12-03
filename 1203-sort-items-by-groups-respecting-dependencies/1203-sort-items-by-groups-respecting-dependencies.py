from collections import defaultdict, deque
from typing import List


class Solution:
    def sortItems(self, n: int, m: int, group: List[int], beforeItems: List[List[int]]) -> List[int]:
        next_group_id = m
        for i in range(n):
            if group[i] == -1:
                group[i] = next_group_id
                next_group_id += 1

        total_groups = next_group_id

        group_adj = defaultdict(set)
        group_indegree = [0] * total_groups

        item_adj = defaultdict(list)
        item_indegree = [0] * n

        for curr in range(n):
            g_curr = group[curr]
            for prev in beforeItems[curr]:
                g_prev = group[prev]
                if g_prev != g_curr:
                    if g_curr not in group_adj[g_prev]:
                        group_adj[g_prev].add(g_curr)
                        group_indegree[g_curr] += 1
                else:
                    # Only track item edges within the same group
                    item_adj[prev].append(curr)
                    item_indegree[curr] += 1

        def topo_sort(nodes: List[int], adj: dict, indegree: List[int]) -> List[int]:
            queue = deque([u for u in nodes if indegree[u] == 0])
            order = []
            while queue:
                u = queue.popleft()
                order.append(u)
                for v in adj[u]:
                    indegree[v] -= 1
                    if indegree[v] == 0:
                        queue.append(v)
            return order if len(order) == len(nodes) else []

        sorted_groups = topo_sort(list(range(total_groups)), group_adj, group_indegree)
        if not sorted_groups:
            return []

        items_in_group = defaultdict(list)
        for i in range(n):
            items_in_group[group[i]].append(i)

        result = []
        for g in sorted_groups:
            group_items = items_in_group[g]
            if not group_items:
                continue
            ordered = topo_sort(group_items, item_adj, item_indegree)
            if not ordered:
                return []
            result.extend(ordered)

        return result
