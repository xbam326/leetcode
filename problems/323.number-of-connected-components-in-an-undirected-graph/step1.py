# https://neetcode.io/problems/count-connected-components/question
import collections


class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        unvisited = set(range(n))
        small_to_large_edges = collections.defaultdict(set)
        for node1, node2 in edges:
            small_to_large_edges[node1].add(node2)
            small_to_large_edges[node2].add(node1)

        connected_component_count = 0

        while unvisited:
            node = unvisited.pop()
            connected_component_count += 1
            connected_component = [node]

            while connected_component:
                connected_node = connected_component.pop()
                for node in small_to_large_edges[connected_node]:
                    if node not in unvisited:
                        continue
                    connected_component.append(node)
                    unvisited.remove(node)

        return connected_component_count
