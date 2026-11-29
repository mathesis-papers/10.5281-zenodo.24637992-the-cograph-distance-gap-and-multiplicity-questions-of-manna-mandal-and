from collections import deque
from fractions import Fraction
from itertools import combinations


def distances(graph):
    order = len(graph)
    for vertices in combinations(range(order), 4):
        subset = set(vertices)
        assert sorted(len(graph[vertex] & subset) for vertex in vertices) != [1, 1, 2, 2]
    matrix = []
    for start in range(order):
        distances = {start: 0}
        queue = deque([start])
        while queue:
            vertex = queue.popleft()
            for neighbor in graph[vertex] - distances.keys():
                distances[neighbor] = distances[vertex] + 1
                queue.append(neighbor)
        assert len(distances) == order
        matrix.append([distances[end] for end in range(order)])
    return matrix


def distance_matrix(edge_count):
    order = 2 * edge_count + 2
    graph = [{*range(1, order)}] + [{0} for _ in range(1, order)]
    for left in range(2, order, 2):
        right = left + 1
        graph[left].add(right)
        graph[right].add(left)
    return distances(graph)


def determinant(matrix, parameter):
    order = len(matrix)
    rows = [[Fraction(parameter * (row == col) - matrix[row][col])
             for col in range(order)] for row in range(order)]
    result = Fraction(1)
    for col in range(order):
        pivot = next((row for row in range(col, order) if rows[row][col]), None)
        if pivot is None:
            return Fraction(0)
        if pivot != col:
            rows[col], rows[pivot] = rows[pivot], rows[col]
            result = -result
        divisor = rows[col][col]
        result *= divisor
        for row in range(col + 1, order):
            factor = rows[row][col] / divisor
            if factor:
                for offset in range(col + 1, order):
                    rows[row][offset] -= factor * rows[col][offset]
                rows[row][col] = 0
    return result


def shifted_cubic(edge_count, offset):
    return 3 - (6 * edge_count - 1) * offset - (4 * edge_count + 3) * offset**2 - offset**3


def multiplicity(matrix, parameter):
    order = len(matrix)
    rows = [[Fraction(parameter * (row == col) - matrix[row][col])
             for col in range(order)] for row in range(order)]
    rank = 0
    for col in range(order):
        pivot = next((row for row in range(rank, order) if rows[row][col]), None)
        if pivot is None:
            continue
        rows[rank], rows[pivot] = rows[pivot], rows[rank]
        for row in range(rank + 1, order):
            factor = rows[row][col] / rows[rank][col]
            if factor:
                for offset in range(col, order):
                    rows[row][offset] -= factor * rows[rank][offset]
        rank += 1
    return order - rank


def check_sharpness(part_count, part_size, universal_count, isolate_count):
    first_part = universal_count + isolate_count
    order = first_part + part_count * part_size
    graph = [set() for _ in range(order)]
    for left, right in combinations(range(order), 2):
        if left < universal_count or (
            left >= first_part and
            (left - first_part) // part_size != (right - first_part) // part_size
        ):
            graph[left].add(right)
            graph[right].add(left)
    closed = [neighbors | {vertex} for vertex, neighbors in enumerate(graph)]
    multipartite = range(first_part, order)
    for left, right in combinations(range(order), 2):
        incomparable = not (graph[left] <= closed[right] or graph[right] <= closed[left])
        different_parts = (left in multipartite and right in multipartite and
                           (left - first_part) // part_size != (right - first_part) // part_size)
        assert incomparable == different_parts
    matrix = distances(graph)
    expected = part_count - 1 + (
        universal_count * isolate_count == (part_size - 1) * (part_size + 2 * isolate_count)
    )
    assert multiplicity(matrix, part_size - 2) == expected
    print(f"k={part_count}, s={part_size}, ell={universal_count}, t={isolate_count}: "
          f"P4-free and connected; width {part_count}, multiplicity {expected} at {part_size - 2}.")


def main():
    for edge_count in range(1, 9):
        matrix = distance_matrix(edge_count)
        order = len(matrix)
        quotient = [[0, 1, 2 * edge_count], [1, 0, 4 * edge_count], [1, 2, 4 * edge_count - 3]]
        cells = [[0], [1], list(range(2, order))]
        for cell, expected in zip(cells, quotient, strict=True):
            for row in cell:
                assert [sum(matrix[row][col] for col in block) for block in cells] == expected
        for parameter in range(-4, order - 3):
            cubic = shifted_cubic(edge_count, -2 - parameter)
            assert determinant(quotient, parameter) == cubic
            factored = (parameter + 1)**edge_count * (parameter + 3)**(edge_count - 1) * cubic
            assert determinant(matrix, parameter) == factored
        bound = Fraction(1, 2 * edge_count)
        assert determinant(quotient, -2) == 3
        assert determinant(quotient, -2 - bound) == -bound * (1 + 3 * bound + bound**2) < 0
        print(f"r={edge_count}: P4-free and connected; quotient, characteristic polynomial and endpoint signs agree.")
    for part_count in (2, 3, 4):
        for part_size in (2, 3, 4):
            isolate_count = part_size * (part_size - 1)
            for universal_count in (1, 2 * part_size - 1):
                check_sharpness(part_count, part_size, universal_count, isolate_count)
    check_sharpness(2, 3, 6, 3)
    check_sharpness(3, 4, 18, 1)


if __name__ == "__main__":
    main()
