from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path


@dataclass(slots=True)
class ProjectPaths:
    root: Path
    raw_data_dir: Path
    processed_data_dir: Path
    outputs_dir: Path


def build_paths(root: Path | None = None) -> ProjectPaths:
    root_path = root or Path(__file__).resolve().parents[2]
    raw_data_dir = root_path / "data" / "raw"
    processed_data_dir = root_path / "data" / "processed"
    outputs_dir = root_path / "outputs"

    raw_data_dir.mkdir(parents=True, exist_ok=True)
    processed_data_dir.mkdir(parents=True, exist_ok=True)
    outputs_dir.mkdir(parents=True, exist_ok=True)

    return ProjectPaths(
        root=root_path,
        raw_data_dir=raw_data_dir,
        processed_data_dir=processed_data_dir,
        outputs_dir=outputs_dir,
    )
