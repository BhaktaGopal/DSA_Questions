"""834. Sum of Distances in Tree

There is an undirected connected tree with n nodes labeled from 0 to n - 1 and n - 1 edges.

You are given the integer n and the array edges where edges[i] = [ai, bi] indicates that there is an edge between nodes ai and bi in the tree.

Return an array answer of length n where answer[i] is the sum of the distances between the ith node in the tree and all other nodes.

 """
class Solution:
    def sumOfDistancesInTree(self, n: int, edges: list[list[int]]) -> list[int]:
        tree = collections.defaultdict(set)
        res = [0] * n   #res[x] is a sum of distances from x, but which nodes it covers changes between the two passes:
                        #After pass 1: only the nodes below x (its subtree).
                        #After pass 2: all nodes in the tree. This is the answer you return.
        count = [1] * n  #count[x] is how many nodes are in the subtree of x, including x itself. "Subtree" means x and everything below it, with node 0 as the top.
        for i, j in edges:
            tree[i].add(j)
            tree[j].add(i)
#       In the below I am calculating the distance of each node from it's subtree and the number of nodes present in the subtree
        def dfs(root, pre):
            for i in tree[root]:
                if i != pre:
                    dfs(i, root)
                    count[root] += count[i]
                    res[root] += res[i] + count[i]
        # in the below I am calculating the distance for each node from other as -
        # Total_distance[curr_node] = Total_distance[parrent_node]-Total_nodes_in_subtree + Total_nodes - Total_nodes_in_subtree
        def dfs2(root, pre):
            for i in tree[root]:
                if i != pre:
                    res[i] = res[root] - count[i] + n - count[i]
                    dfs2(i, root)
        dfs(0, -1)
        dfs2(0, -1)
        return res