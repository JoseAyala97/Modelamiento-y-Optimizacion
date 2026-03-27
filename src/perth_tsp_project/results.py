from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd


def build_route_dataframe(route: list[int], houses: pd.DataFrame) -> pd.DataFrame:
    houses_by_node = houses.set_index("node_id")
    rows = []

    for order, node_id in enumerate(route):
        house = houses_by_node.loc[node_id]
        rows.append(
            {
                "visit_order": order,
                "node_id": node_id,
                "identifier": house["identifier"],
                "suburb": house["suburb"],
                "latitude": house["latitude"],
                "longitude": house["longitude"],
            }
        )

    return pd.DataFrame(rows)


def export_summary(summary_path: Path, suburb: str, houses_count: int, total_distance: float) -> None:
    summary_path.write_text(
        "\n".join(
            [
                "Resumen de ejecucion",
                f"Suburbio analizado: {suburb}",
                f"Numero de viviendas: {houses_count}",
                f"Distancia total del recorrido (km): {total_distance:.3f}",
            ]
        ),
        encoding="utf-8",
    )


def plot_route(route_df: pd.DataFrame, output_path: Path) -> None:
    plt.figure(figsize=(8, 6))
    plt.plot(route_df["longitude"], route_df["latitude"], marker="o", linestyle="-")

    for row in route_df.itertuples(index=False):
        plt.annotate(
            str(row.visit_order),
            (row.longitude, row.latitude),
            textcoords="offset points",
            xytext=(5, 5),
        )

    plt.title("Ruta TSP entre viviendas")
    plt.xlabel("Longitud")
    plt.ylabel("Latitud")
    plt.tight_layout()
    plt.savefig(output_path, dpi=150)
    plt.close()
