"""Problem Table Algorithm (PTA) and Grand Composite Curve calculation."""
from __future__ import annotations

import itertools

import numpy as np


def problem_table(streams: list[dict[str, float | str]], dt_min: float = 10.0) -> dict[str, object]:
    """Run Linnhoff-Hindmarsh PTA for hot/cold streams with Ts, Tt (degC), and CP (kW/K)."""
    shifted_t: set[float] = set()
    parsed = []
    for s in streams:
        ts, tt, cp = float(s["Ts"]), float(s["Tt"]), float(s["CP"])
        stype = str(s["type"]).lower()
        if stype == "hot":
            ts_s, tt_s = ts - dt_min / 2.0, tt - dt_min / 2.0
        else:
            ts_s, tt_s = ts + dt_min / 2.0, tt + dt_min / 2.0
        shifted_t.update([ts_s, tt_s])
        parsed.append((stype, min(ts_s, tt_s), max(ts_s, tt_s), cp))

    temps = sorted(shifted_t, reverse=True)
    dh = []
    for hi, lo in itertools.pairwise(temps):
        cp_hot = sum(cp for t, a, b, cp in parsed if t == "hot" and a <= lo + 1e-9 and b >= hi - 1e-9)
        cp_cold = sum(cp for t, a, b, cp in parsed if t != "hot" and a <= lo + 1e-9 and b >= hi - 1e-9)
        dh.append((cp_hot - cp_cold) * (hi - lo))  # Positive = surplus from hot

    raw_cascade = [0.0]
    for d in dh:
        raw_cascade.append(raw_cascade[-1] + d)
    qh_min = max(0.0, -min(raw_cascade))
    feasible = [r + qh_min for r in raw_cascade]
    qc_min = feasible[-1]
    pinch_idx = int(np.argmin(feasible))
    # Energy conservation check: sum(CP*dT_hot) + QH_min == sum(CP*dT_cold) + QC_min
    hot_total = sum(float(s["CP"]) * abs(float(s["Ts"]) - float(s["Tt"])) for s in streams if str(s["type"]).lower() == "hot")
    cold_total = sum(float(s["CP"]) * abs(float(s["Ts"]) - float(s["Tt"])) for s in streams if str(s["type"]).lower() != "hot")
    return {
        "dt_min_K": dt_min,
        "QH_min_kW": float(qh_min),
        "QC_min_kW": float(qc_min),
        "max_recovery_kW": float(hot_total - qc_min),
        "pinch_T_shifted_C": float(temps[pinch_idx]),
        "T_shifted_C": temps,
        "GCC_kW": feasible,
        "energy_balance_residual_kW": float((hot_total + qh_min) - (cold_total + qc_min)),
    }
