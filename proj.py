# AI Usage:
# Write details about how you used AI for this project.

from __future__ import annotations

from collections import deque

class Graph():
    def __init__(self,
                 v : int):
        self.v = v
        self.al = [[] for _ in range(v)]

    def dump(self):
        print(self.al)

    def addEdge(self,x,y):
        self.al[y].append(x)
        self.al[y].sort()

    def check(self):
        #return("NO" if (self.al == None or self.al == []) else "YES")
        return "YES" if len(self.khan()) == self.v else "NO"

    def khan(self):
        R = []
        indegree = [0] * self.v
        queue = deque()

        for i in range(self.v):
            for j in self.al[i]:
                indegree[j] += 1

        for i in range(self.v):
            if indegree[i] == 0:
                queue.append(i)

        while queue:
            top = queue.popleft()
            R.append(top)
            for next_node in reversed(self.al[top]):
                indegree[next_node] -= 1
                if indegree[next_node] == 0:
                    queue.append(next_node)
        return(R)