"""Lightweight CI checks that do not require the full TensorFlow stack."""

from pathlib import Path

import yaml


def test_voltage_event_config_loads() -> None:
    root = Path(__file__).resolve().parents[1]
    cfg_path = root / "config" / "voltage_event.yaml"
    assert cfg_path.is_file(), f"missing {cfg_path}"
    data = yaml.safe_load(cfg_path.read_text(encoding="utf-8"))
    assert isinstance(data, dict)
    assert data, "config should not be empty"
