"""797. All Paths From Source to Target

Given a directed acyclic graph (DAG) of n nodes labeled from 0 to n - 1, find all possible paths from node 0 to node n - 1 and return them in any order.

The graph is given as follows: graph[i] is a list of all nodes you can visit from node i (i.e., there is a directed edge from node i to node graph[i][j])."""

class Solution:
    def allPathsSourceTarget(self, graph: list[list[int]]) -> list[list[int]]:
        
        res = []
        path = []
        def dfs(src):
            print(path)
            path.append(src)
            if src == len(graph)-1:
                res.append(path[:])
            for i in graph[src]:
                dfs(i)
            path.pop()
        dfs(0)
        return res
            