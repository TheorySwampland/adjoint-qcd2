"""Explore the abelian-ideal Hasse graph, not the QCD lattice Hamiltonian.

Run: uv run --with numpy --with sympy python work/subset-spectrum.py
"""

from math import pi, sin

import numpy as np
import sympy as sp


def partitions(rank):
    result = []

    def append_row(row, last, shape):
        if row == rank - 1:
            height = sum(length > 0 for length in shape)
            if height + shape[0] <= rank:
                result.append(tuple(length for length in shape if length))
            return
        for length in range(min(last, rank - row - 1) + 1):
            append_row(row + 1, length, shape + [length])

    append_row(0, rank - 1, [])
    return result


def graph(rank):
    shape = partitions(rank)
    ideal = [
        frozenset(
            (row, column)
            for row, length in enumerate(partition)
            for column in range(rank - length, rank)
        )
        for partition in shape
    ]

    def affine_label(roots):
        weight = [0] * rank
        for row, column in roots:
            weight[row] += 1
            weight[column] -= 1
        return (rank - weight[0] + weight[-1],) + tuple(
            weight[i] - weight[i + 1] for i in range(rank - 1)
        )

    label = [affine_label(roots) for roots in ideal]
    index = {weight: i for i, weight in enumerate(label)}
    rotation = [index[(weight[-1],) + weight[:-1]] for weight in label]
    adjacency = np.array(
        [[int(len(a ^ b) == 1) for b in ideal] for a in ideal], dtype=int
    )
    return adjacency, rotation


def rotation_orbits(rotation):
    visited = set()
    result = []
    for start in range(len(rotation)):
        if start in visited:
            continue
        orbit = []
        vertex = start
        while vertex not in visited:
            orbit.append(vertex)
            visited.add(vertex)
            vertex = rotation[vertex]
        result.append(orbit)
    return result


def sector_error(rank, adjacency, rotation):
    orbit = rotation_orbits(rotation)
    error = 0.0
    for sector in range(rank):
        basis = []
        for cycle in orbit:
            if sector * len(cycle) % rank:
                continue
            vector = np.zeros(len(rotation), dtype=complex)
            for position, vertex in enumerate(cycle):
                vector[vertex] = np.exp(-2j * pi * sector * position / rank) / np.sqrt(
                    len(cycle)
                )
            basis.append(vector)
        transform = np.array(basis).T
        actual = np.linalg.eigvalsh(transform.conj().T @ (-adjacency) @ transform)
        prediction = []
        for subset in range(1 << (rank - 1)):
            charge = sum(j for j in range(1, rank) if subset >> (j - 1) & 1)
            if charge % rank == sector:
                prediction.append(
                    sum(
                        (2 * (subset >> (j - 1) & 1) - 1) * sin(pi * j / rank)
                        for j in range(1, rank)
                    )
                )
        assert len(actual) == len(prediction)
        error = max(error, float(np.max(np.abs(actual - np.sort(prediction)))))
    return error


if __name__ == "__main__":
    for rank in range(2, 9):
        adjacency, rotation = graph(rank)
        assert adjacency.shape == (2 ** (rank - 1),) * 2
        assert np.array_equal(adjacency, adjacency[np.ix_(rotation, rotation)])
        error = sector_error(rank, adjacency, rotation)
        print(f"N={rank}: vertices={len(rotation)}, maximum sector error={error:.3g}")
        if rank <= 6:
            polynomial = sp.factor(sp.Matrix(adjacency.tolist()).charpoly().as_expr())
            print(f"  exact characteristic polynomial: {polynomial}")
