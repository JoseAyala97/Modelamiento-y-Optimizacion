from __future__ import annotations

from pathlib import Path

import pandas as pd


DEFAULT_COLUMN_CANDIDATES = {
    "suburb": ["suburb", "Suburb", "SUBURB"],
    "latitude": ["latitude", "Latitude", "LATITUDE", "lat", "Lat"],
    "longitude": ["longitude", "Longitude", "LONGITUDE", "lon", "lng", "Long"],
    "identifier": ["address", "Address", "ADDRESS", "id", "ID", "house_id", "HouseID"],
}


def load_dataset(csv_path: str | Path) -> pd.DataFrame:
    csv_path = Path(csv_path)
    if not csv_path.exists():
        raise FileNotFoundError(f"No se encontro el archivo CSV: {csv_path}")
    return pd.read_csv(csv_path)


def resolve_columns(
    dataframe: pd.DataFrame,
    suburb_column: str | None = None,
    lat_column: str | None = None,
    lon_column: str | None = None,
    id_column: str | None = None,
) -> dict[str, str]:
    resolved = {
        "suburb": suburb_column,
        "latitude": lat_column,
        "longitude": lon_column,
        "identifier": id_column,
    }

    for logical_name, explicit_name in resolved.items():
        if explicit_name:
            if explicit_name not in dataframe.columns:
                raise ValueError(
                    f"La columna indicada para {logical_name!r} no existe: {explicit_name}"
                )
            continue

        for candidate in DEFAULT_COLUMN_CANDIDATES[logical_name]:
            if candidate in dataframe.columns:
                resolved[logical_name] = candidate
                break

        if not resolved[logical_name]:
            available = ", ".join(dataframe.columns.astype(str))
            raise ValueError(
                f"No se pudo detectar la columna para {logical_name}. "
                f"Columnas disponibles: {available}"
            )

    return {key: value for key, value in resolved.items() if value is not None}
