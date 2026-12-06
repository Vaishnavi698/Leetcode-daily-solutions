from collections import defaultdict
from typing import List


class Solution:

  def validArrangement(self, pairs: List[List[int]]) -> List[List[int]]:
    adj = defaultdict(list)
    diff = defaultdict(int)  # out_degree - in_degree

    for u, v in pairs:
      adj[u].append(v)
      diff[u] += 1
      diff[v] -= 1

    start = pairs[0][0]
    for node, d in diff.items():
      if d == 1:
        start = node
        break

    # Iterative Hierholzer's algorithm to avoid RecursionError
    stack = [start]
    path = []

    while stack:
      u = stack[-1]
      if adj[u]:
        stack.append(adj[u].pop())
      else:
        path.append(stack.pop())

    path.reverse()
    return [[path[i], path[i + 1]] for i in range(len(path) - 1)]
