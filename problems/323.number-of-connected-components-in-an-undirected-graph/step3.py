# https://neetcode.io/problems/count-connected-components/question
import collections


class Solution:
    def countComponents(self, n: int, edges: list[list[int]]) -> int:
        unvisited_vertices = set(range(n))
        vertex_to_neghbers = collections.defaultdict(set)
        for vertex1, vertex2 in edges:
            vertex_to_neghbers[vertex1].add(vertex2)
            vertex_to_neghbers[vertex2].add(vertex1)

        component_count = 0
        while unvisited_vertices:
            vertex = unvisited_vertices.pop()
            component_count += 1
            traversed_vertices = [vertex]

            while traversed_vertices:
                vertex = traversed_vertices.pop()
                for neighber in vertex_to_neghbers[vertex]:
                    if neighber not in unvisited_vertices:
                        continue
                    traversed_vertices.append(neighber)
                    unvisited_vertices.remove(neighber)

        return component_count
