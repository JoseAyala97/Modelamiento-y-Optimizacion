from __future__ import annotations

import pulp
import pandas as pd


def solve_tsp(distance_matrix: pd.DataFrame) -> tuple[list[int], float, str]:
    from .tsp_model import build_tsp_problem

    problem, x, _ = build_tsp_problem(distance_matrix)
    solver = pulp.PULP_CBC_CMD(msg=False)
    problem.solve(solver)

    status = pulp.LpStatus[problem.status]
    if status != "Optimal":
        raise RuntimeError(f"El solver no encontro una solucion optima. Estado: {status}")

    active_edges = {
        i: j
        for (i, j), variable in x.items()
        if variable.value() is not None and variable.value() > 0.5
    }

    start = distance_matrix.index[0]
    route = [start]
    current = start

    while True:
        current = active_edges[current]
        route.append(current)
        if current == start:
            break
        if len(route) > len(distance_matrix) + 1:
            raise RuntimeError("No fue posible reconstruir una ruta valida.")

    total_distance = sum(
        float(distance_matrix.loc[route[idx], route[idx + 1]]) for idx in range(len(route) - 1)
    )
    return route, total_distance, status
