from __future__ import annotations

import argparse
from pathlib import Path

from .config import build_paths
from .distance_matrix import build_distance_matrix
from .load_data import load_dataset, resolve_columns
from .preprocess import prepare_houses
from .results import build_route_dataframe, export_summary, plot_route
from .solver import solve_tsp


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Resolver un TSP sobre viviendas de Perth.")
    parser.add_argument("--csv", required=True, help="Ruta al archivo CSV del dataset.")
    parser.add_argument("--suburb", required=True, help="Suburbio a analizar.")
    parser.add_argument("--max-houses", type=int, default=8, help="Maximo de viviendas a usar.")
    parser.add_argument("--suburb-column", default=None, help="Nombre de la columna de suburbio.")
    parser.add_argument("--lat-column", default=None, help="Nombre de la columna de latitud.")
    parser.add_argument("--lon-column", default=None, help="Nombre de la columna de longitud.")
    parser.add_argument("--id-column", default=None, help="Nombre de la columna identificadora.")
    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()

    paths = build_paths()
    csv_path = Path(args.csv)

    dataset = load_dataset(csv_path)
    columns = resolve_columns(
        dataset,
        suburb_column=args.suburb_column,
        lat_column=args.lat_column,
        lon_column=args.lon_column,
        id_column=args.id_column,
    )
    houses = prepare_houses(
        dataset,
        columns=columns,
        suburb_name=args.suburb,
        max_houses=args.max_houses,
    )
    distance_matrix = build_distance_matrix(houses)
    route, total_distance, _ = solve_tsp(distance_matrix)
    route_df = build_route_dataframe(route, houses)

    houses_output = paths.processed_data_dir / "selected_houses.csv"
    matrix_output = paths.outputs_dir / "distance_matrix.csv"
    route_output = paths.outputs_dir / "route_result.csv"
    summary_output = paths.outputs_dir / "summary.txt"
    plot_output = paths.outputs_dir / "route_plot.png"

    houses.to_csv(houses_output, index=False)
    distance_matrix.to_csv(matrix_output, index=True)
    route_df.to_csv(route_output, index=False)
    export_summary(summary_output, args.suburb, len(houses), total_distance)
    plot_route(route_df, plot_output)

    print("Proyecto ejecutado correctamente.")
    print(f"Suburbio: {args.suburb}")
    print(f"Viviendas analizadas: {len(houses)}")
    print(f"Distancia total (km): {total_distance:.3f}")
    print(f"Resultados guardados en: {paths.outputs_dir}")


if __name__ == "__main__":
    main()
