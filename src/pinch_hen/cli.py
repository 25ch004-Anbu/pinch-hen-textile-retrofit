from __future__ import annotations

import argparse
import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

from pinch_hen.pinch import problem_table

DYE_STREAMS = [
    {"name": "Dye Effluent 1", "type": "hot", "Ts": 95.0, "Tt": 35.0, "CP": 4.2},
    {"name": "Wash Overflow", "type": "hot", "Ts": 78.0, "Tt": 30.0, "CP": 2.8},
    {"name": "Stenter Exhaust", "type": "hot", "Ts": 140.0, "Tt": 65.0, "CP": 1.6},
    {"name": "Fresh Dye Water", "type": "cold", "Ts": 28.0, "Tt": 90.0, "CP": 3.5},
    {"name": "Boiler Makeup", "type": "cold", "Ts": 28.0, "Tt": 115.0, "CP": 2.1},
    {"name": "Scouring Bath", "type": "cold", "Ts": 32.0, "Tt": 85.0, "CP": 2.9},
]


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--out-dir", default="results")
    out_dir = Path(p.parse_args().out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    res = problem_table(DYE_STREAMS, dt_min=10.0)
    dts = [5.0, 10.0, 15.0, 20.0, 25.0]
    qhs = [problem_table(DYE_STREAMS, dt)["QH_min_kW"] for dt in dts]
    fig, axes = plt.subplots(1, 2, figsize=(11.5, 4.4), dpi=180)
    axes[0].plot(res["GCC_kW"], res["T_shifted_C"], "o-", color="#2563eb", lw=2)
    axes[0].axhline(res["pinch_T_shifted_C"], color="#dc2626", ls="--", label=f"Pinch={res['pinch_T_shifted_C']:.1f}°C")
    axes[0].set(xlabel="Net Heat Flow (kW)", ylabel="Shifted Temperature T* (°C)", title="Grand Composite Curve (ΔT_min=10 K)")
    axes[0].legend(fontsize=8)
    axes[0].grid(alpha=0.25)
    axes[1].plot(dts, qhs, "s-", color="#0f766e", lw=2)
    axes[1].set(xlabel="ΔT_min (K)", ylabel="Q_H,min (kW)", title="Hot Utility vs ΔT_min")
    axes[1].grid(alpha=0.25)
    fig.tight_layout()
    fig.savefig(out_dir / "overview.png", dpi=180, bbox_inches="tight")
    plt.close(fig)
    (out_dir / "summary.json").write_text(json.dumps({"project_id": "A-02", "data_origin": "synthetic_industrial_stream_table", "result": res, "dt_sweep": dict(zip(map(str, dts), qhs, strict=True))}, indent=2), encoding="utf-8")
    (out_dir / "VERIFICATION_REPORT.md").write_text(f"# A-02 Verification Report\n\n- **Q_H,min:** {res['QH_min_kW']:.2f} kW | **Q_C,min:** {res['QC_min_kW']:.2f} kW\n- **Max Heat Recovery:** {res['max_recovery_kW']:.2f} kW | **Pinch T*:** {res['pinch_T_shifted_C']:.1f} °C\n- **Energy balance residual:** {res['energy_balance_residual_kW']:.2e} kW\n", encoding="utf-8")


if __name__ == "__main__":
    main()
