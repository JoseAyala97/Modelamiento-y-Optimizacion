from __future__ import annotations

import pandas as pd


def prepare_houses(
    dataframe: pd.DataFrame,
    columns: dict[str, str],
    suburb_name: str,
    max_houses: int,
) -> pd.DataFrame:
    required_cols = [
        columns["suburb"],
        columns["latitude"],
        columns["longitude"],
        columns["identifier"],
    ]
    selected = dataframe.loc[:, required_cols].copy()
    selected.columns = ["suburb", "latitude", "longitude", "identifier"]

    selected["suburb"] = selected["suburb"].astype(str).str.strip()
    filtered = selected[selected["suburb"].str.casefold() == suburb_name.strip().casefold()]

    if filtered.empty:
        raise ValueError(f"No se encontraron viviendas para el suburbio: {suburb_name}")

    filtered = filtered.dropna(subset=["latitude", "longitude", "identifier"])
    filtered["latitude"] = pd.to_numeric(filtered["latitude"], errors="coerce")
    filtered["longitude"] = pd.to_numeric(filtered["longitude"], errors="coerce")
    filtered = filtered.dropna(subset=["latitude", "longitude"])
    filtered = filtered.drop_duplicates(subset=["identifier"]).reset_index(drop=True)

    if len(filtered) < 3:
        raise ValueError(
            "Se requieren al menos 3 viviendas validas para formular un TSP cerrado."
        )

    if max_houses > 0:
        filtered = filtered.head(max_houses).copy()

    filtered.insert(0, "node_id", range(len(filtered)))
    return filtered
