"""Constraints on Hasse edge coefficients; no QCD lattice diagonalization.

Run: uv run --with numpy --with sympy python work/hasse-weight.py
"""

import importlib.util
import sys
from math import pi, sin, sqrt, tan
from pathlib import Path

import numpy as np


sys.dont_write_bytecode = True
spec = importlib.util.spec_from_file_location(
    "subset_spectrum", Path(__file__).with_name("subset-spectrum.py")
)
subset = importlib.util.module_from_spec(spec)
spec.loader.exec_module(subset)


def character_vector(rank, partition):
    weight = np.zeros(rank)
    for row, length in enumerate(partition):
        for column in range(rank - length, rank):
            weight[row] += 1
            weight[column] -= 1
    dimension = 1.0
    for i in range(rank):
        for j in range(i + 1, rank):
            dimension *= sin(pi * (weight[i] - weight[j] + j - i) / (2 * rank))
            dimension /= sin(pi * (j - i) / (2 * rank))
    eigenvalue = np.exp(-1j * pi * (weight + (rank - 1) / 2 - np.arange(rank)) / rank)
    character = np.zeros(rank + 1, dtype=complex)
    character[0] = 1
    for value in eigenvalue:
        character[1:] += value * character[:-1].copy()
    return sqrt(dimension) * character[:rank]


def edge_orbits(adjacency, rotation, conjugation):
    edges = {
        (i, j)
        for i in range(len(rotation))
        for j in range(i + 1, len(rotation))
        if adjacency[i, j]
    }
    result = []
    while edges:
        first = min(edges)
        orbit, pending = {first}, [first]
        while pending:
            a, b = pending.pop()
            for permutation in [rotation, conjugation]:
                edge = tuple(sorted((permutation[a], permutation[b])))
                if edge not in orbit:
                    orbit.add(edge)
                    pending.append(edge)
        edges -= orbit
        result.append(orbit)
    return result


def nullity(matrix):
    singular = np.linalg.svd(np.concatenate([matrix.real, matrix.imag]), compute_uv=False)
    return len(singular) - np.count_nonzero(singular > 1e-10 * singular[0])


for rank in range(2, 10):
    adjacency, rotation = subset.graph(rank)
    partition = subset.partitions(rank)
    index = {shape: i for i, shape in enumerate(partition)}
    conjugation = [
        index[tuple(sum(length > j for length in shape) for j in range(shape[0] if shape else 0))]
        for shape in partition
    ]
    vector = np.array([character_vector(rank, shape) for shape in partition])
    eigenvalue = np.array([1 / tan(pi / (2 * rank)) - 2 * sin(pi * p / rank) for p in range(rank)])
    residual = np.max(np.abs(adjacency @ vector - vector * eigenvalue))
    orbit = edge_orbits(adjacency, rotation, conjugation)
    coefficient = np.zeros((len(partition), rank, len(orbit)), dtype=complex)
    for k, cycle in enumerate(orbit):
        for i, j in cycle:
            coefficient[i, :, k] += vector[j]
            coefficient[j, :, k] += vector[i]
    pf_nullity = nullity(coefficient[:, 0, :])
    full_nullity = nullity(coefficient.reshape((-1, len(orbit))))
    print(
        f"N={rank}: edge orbits={len(orbit)}, PF nullity={pf_nullity}, "
        f"full nullity={full_nullity}, eigenpair residual={residual:.3g}"
    )
