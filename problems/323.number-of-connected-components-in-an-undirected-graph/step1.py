# https://neetcode.io/problems/count-connected-components/question
import collections


class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        unvisited = set(range(n))
        edge_dict = collections.defaultdict(set)
        for node1, node2 in edges:
            edge_dict[node1].add(node2)
            edge_dict[node2].add(node1)

        connected_component_count = 0

        while unvisited:
            node = unvisited.pop()
            connected_component_count += 1
            connected_component = [node]

            while connected_component:
                connected_node = connected_component.pop()
                for node in edge_dict[connected_node]:
                    if node not in unvisited:
                        continue
                    connected_component.append(node)
                    unvisited.remove(node)

        return connected_component_count
