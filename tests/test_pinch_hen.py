import pytest

from pinch_hen.pinch import problem_table


def test_energy_balance_and_textbook_pinch():
    streams = [
        {"type": "hot", "Ts": 170.0, "Tt": 60.0, "CP": 2.0},
        {"type": "hot", "Ts": 150.0, "Tt": 30.0, "CP": 1.5},
        {"type": "cold", "Ts": 20.0, "Tt": 135.0, "CP": 3.0},
        {"type": "cold", "Ts": 80.0, "Tt": 140.0, "CP": 4.0},
    ]
    r = problem_table(streams, dt_min=10.0)
    assert abs(r["energy_balance_residual_kW"]) < 1e-9
    assert r["QH_min_kW"] == pytest.approx(185.0, abs=1.0)
    assert r["QC_min_kW"] == pytest.approx(0.0, abs=1.0)
