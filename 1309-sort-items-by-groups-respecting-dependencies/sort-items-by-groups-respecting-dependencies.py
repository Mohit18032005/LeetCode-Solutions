from collections import defaultdict, deque


class Solution:
    def sortItems(
        self, n: int, m: int, group: list[int], beforeItems: list[list[int]]
    ) -> list[int]:
        next_group_id = m
        item_group = [0] * n
        group_members: dict[int, list[int]] = defaultdict(list)

        for i in range(n):
            if group[i] == -1:
                item_group[i] = next_group_id
                next_group_id += 1
            else:
                item_group[i] = group[i]
            group_members[item_group[i]].append(i)

        total_groups = next_group_id
        group_adj: list[list[int]] = [[] for _ in range(total_groups)]
        group_indeg = [0] * total_groups

        item_adj: list[list[int]] = [[] for _ in range(n)]
        item_indeg = [0] * n

        for v in range(n):
            gv = item_group[v]
            for u in beforeItems[v]:
                gu = item_group[u]
                if gu != gv:
                    group_adj[gu].append(gv)
                    group_indeg[gv] += 1
                else:
                    item_adj[u].append(v)
                    item_indeg[v] += 1

        def topo_sort(nodes: list[int], adj: list[list[int]], indeg: list[int]) -> list[int]:
            q = deque(node for node in nodes if indeg[node] == 0)
            order: list[int] = []
            while q:
                curr = q.popleft()
                order.append(curr)
                for nxt in adj[curr]:
                    indeg[nxt] -= 1
                    if indeg[nxt] == 0:
                        q.append(nxt)
            return order if len(order) == len(nodes) else []

        sorted_groups = topo_sort(list(range(total_groups)), group_adj, group_indeg)
        if not sorted_groups:
            return []

        sorted_by_group: dict[int, list[int]] = {}
        for g in sorted_groups:
            members = group_members[g]
            if not members:
                sorted_by_group[g] = []
                continue
            ordered_items = topo_sort(members, item_adj, item_indeg)
            if not ordered_items:
                return []
            sorted_by_group[g] = ordered_items

        ans: list[int] = []
        for g in sorted_groups:
            ans.extend(sorted_by_group[g])
        return ans