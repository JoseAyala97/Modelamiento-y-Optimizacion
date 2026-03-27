from __future__ import annotations

import pulp
import pandas as pd


def build_tsp_problem(distance_matrix: pd.DataFrame) -> tuple[pulp.LpProblem, dict, dict]:
    nodes = list(distance_matrix.index)
    problem = pulp.LpProblem("Perth_House_TSP", pulp.LpMinimize)

    x = pulp.LpVariable.dicts(
        "x",
        ((i, j) for i in nodes for j in nodes if i != j),
        lowBound=0,
        upBound=1,
        cat=pulp.LpBinary,
    )

    u = pulp.LpVariable.dicts("u", nodes, lowBound=0, upBound=len(nodes) - 1, cat=pulp.LpInteger)

    problem += pulp.lpSum(
        distance_matrix.loc[i, j] * x[i, j] for i in nodes for j in nodes if i != j
    )

    for i in nodes:
        problem += pulp.lpSum(x[i, j] for j in nodes if i != j) == 1, f"one_out_{i}"
        problem += pulp.lpSum(x[j, i] for j in nodes if i != j) == 1, f"one_in_{i}"

    depot = nodes[0]
    for i in nodes:
        if i == depot:
            continue
        for j in nodes:
            if j == depot or i == j:
                continue
            problem += u[i] - u[j] + len(nodes) * x[i, j] <= len(nodes) - 1, f"mtz_{i}_{j}"

    problem += u[depot] == 0, "depot_order"

    return problem, x, u
