# https://neetcode.io/problems/count-connected-components/question
class UnionFind:
    def __init__(self, n: int):
        self.parents = list(range(n))

    def find(self, n):
        if self.parents[n] == n:
            return n
        return self.find(self.parents[n])

    def union(self, node1, node2):
        node1_parent = self.find(node1)
        node2_parent = self.find(node2)

        if node1_parent == node2_parent:
            return

        if node1_parent > node2_parent:
            node1_parent, node2_parent = node2_parent, node1_parent

        self.parents[node2_parent] = node1_parent


class Solution:
    def countComponents(self, n: int, edges: list[list[int]]) -> int:
        uf = UnionFind(n)

        for edge in edges:
            node1, node2 = edge
            uf.union(node1, node2)

        root_nodes = set()
        for i in range(n):
            root_nodes.add(uf.find(i))

        return len(root_nodes)
