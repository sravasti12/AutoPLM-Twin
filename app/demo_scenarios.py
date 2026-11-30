"""Integrity-checked synthetic inputs for the public vehicle; never accesses a database."""

import copy
import json
from importlib.resources import files
from pathlib import Path
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field

from app.data import generate
from app.models import Dataset
from app.public_samples import artifact_hash, load_sample

Sample = Literal["synthetic-equivalent", "synthetic-hardware-revision-drift"]


class VehicleBaseline(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)
    sample_id: Sample
    dataset: Dataset


class VehicleBaselines(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)
    schema_version: Literal["1.0"]
    synthetic: Literal[True]
    generator: Literal["app.data.generate"]
    seed: Literal[42]
    baselines: list[VehicleBaseline] = Field(min_length=2, max_length=2)


def build_vehicle_baselines(destination: Path) -> None:
    """Build from the existing two synthetic scenarios; never import private publications."""
    original = generate(1, seed=42)[1].documents()
    entries = []
    for identifier in ("synthetic-equivalent", "synthetic-hardware-revision-drift"):
        records = copy.deepcopy(original)
        if identifier == "synthetic-hardware-revision-drift":
            next(row for row in records if row["id"] == "F0000-brake")["hardware_revision"] = "Z"
        entries.append({"sample_id": identifier, "dataset": {"records": records}})
    document = VehicleBaselines.model_validate({
        "schema_version": "1.0", "synthetic": True, "generator": "app.data.generate",
        "seed": 42, "baselines": entries,
    }).model_dump(mode="json")
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "vehicle_baseline_v1.json").write_text(json.dumps(document, indent=2) + "\n", "utf-8")
    (destination / "vehicle_manifest_v1.json").write_text(json.dumps({
        "schema_version": "1.0", "synthetic": True, "artifact_sha256": artifact_hash(document),
    }, indent=2) + "\n", "utf-8")


def load_vehicle_baseline(sample_id: str = "synthetic-equivalent") -> list[dict]:
    # The existing loader validates the sample identifier and independent public projection hash.
    sample = load_sample(sample_id).sample
    folder = files("app").joinpath("public_data")
    document = json.loads(folder.joinpath("vehicle_baseline_v1.json").read_text(encoding="utf-8"))
    manifest = json.loads(folder.joinpath("vehicle_manifest_v1.json").read_text(encoding="utf-8"))
    if (
        set(manifest) != {"schema_version", "synthetic", "artifact_sha256"}
        or manifest["schema_version"] != "1.0" or manifest["synthetic"] is not True
        or artifact_hash(document) != manifest["artifact_sha256"]
    ):
        raise ValueError("Synthetic visual baseline integrity failed")
    baselines = VehicleBaselines.model_validate(document).baselines
    if len({entry.sample_id for entry in baselines}) != len(baselines):
        raise ValueError("Duplicate synthetic visual baseline")
    records = next(entry.dataset.documents() for entry in baselines if entry.sample_id == sample_id)
    if len(records) > 128 or len({row["id"] for row in records}) != len(records):
        raise ValueError("Synthetic visual baseline identities or bounds failed")
    if artifact_hash({"records": records}) != sample.provenance.target_records_sha256:
        raise ValueError("Visual inputs do not match recorded sample provenance")
    return copy.deepcopy(records)


def load_vehicle_pair(sample_id: str) -> tuple[list[dict], list[dict]]:
    """The existing two reviewed samples share the packaged equivalent source; no DB fallback."""
    sample = load_sample(sample_id).sample
    source = load_vehicle_baseline("synthetic-equivalent")
    target = load_vehicle_baseline(sample_id)
    if artifact_hash({"records": source}) != sample.provenance.source_records_sha256:
        raise ValueError("Visual source does not match recorded sample provenance")
    return source, target
