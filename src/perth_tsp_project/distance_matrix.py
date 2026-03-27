from __future__ import annotations

from math import asin, cos, radians, sin, sqrt

import pandas as pd


EARTH_RADIUS_KM = 6371.0


def haversine_km(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    lat1_rad, lon1_rad, lat2_rad, lon2_rad = map(radians, [lat1, lon1, lat2, lon2])
    delta_lat = lat2_rad - lat1_rad
    delta_lon = lon2_rad - lon1_rad
    a = sin(delta_lat / 2) ** 2 + cos(lat1_rad) * cos(lat2_rad) * sin(delta_lon / 2) ** 2
    c = 2 * asin(sqrt(a))
    return EARTH_RADIUS_KM * c


def build_distance_matrix(houses: pd.DataFrame) -> pd.DataFrame:
    node_ids = houses["node_id"].tolist()
    matrix = pd.DataFrame(0.0, index=node_ids, columns=node_ids, dtype=float)

    for origin in houses.itertuples(index=False):
        for destination in houses.itertuples(index=False):
            if origin.node_id == destination.node_id:
                continue
            matrix.loc[origin.node_id, destination.node_id] = haversine_km(
                origin.latitude,
                origin.longitude,
                destination.latitude,
                destination.longitude,
            )

    return matrix
