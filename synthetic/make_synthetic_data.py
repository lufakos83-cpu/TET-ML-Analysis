"""Generate SYNTHETIC stand-in datasets so the notebooks can be run end to end.

The real IHC H-score data are not public (institutional data governance). This script
creates two Excel files with the same column names and value ranges, so anyone can
execute the pipeline. The numbers are random with a weak artificial signal: results
obtained on them have NO clinical meaning and do not reproduce the paper.

Usage (from the repository root):
    python synthetic/make_synthetic_data.py
"""

from __future__ import annotations

import numpy as np
import pandas as pd

MARKERS = [
    "TEAD 4 EPITHELIAL H-score Cytoplasmic", "TEAD 4 EPITHELIAL H-score Nuclear",
    "LATS1 EPITHELIAL H-score Cytoplasmic", "LATS1 EPITHELIAL H-score Nuclear",
    "YAP EPITHELIAL H-score Cytoplasmic", "YAP EPITHELIAL H-score Nuclear",
    "TAZ EPITHELIAL H-score Cytoplasmic", "TAZ EPITHELIAL H-score Nuclear",
    "EphA2 EPITHELIAL H-score Membranous", "EphA6 EPITHELIAL H-score Membranous",
    "HDAC1 EPITHELIAL H-score Nuclear", "HDAC2_EPITHELIAL_H_SCORE Cytoplasmic",
    "HDAC3 EPITHELIAL H-score Cytoplasmic", "HDAC3 EPITHELIAL H-score Nuclear",
    "HDAC4_EPITHELIAL_H_SCORE Cytoplasmic", "HDAC5 EPITHELIAL H-score Cytoplasmic",
    "HDAC6 EPITHELIAL H-score Cytoplasmic",
    "PD-L1 (SP263) EPITHELIAL H-score Membranous",
    "PD-L1_SP142_EPITHELIAL_H_SCORE Membranous",
]
# Markers that receive a small artificial shift in the positive class (illustration only).
SIGNAL = {"YAP EPITHELIAL H-score Nuclear": 45, "EphA6 EPITHELIAL H-score Membranous": -40,
          "HDAC4_EPITHELIAL_H_SCORE Cytoplasmic": 35, "TAZ EPITHELIAL H-score Nuclear": 30}
LOW_RISK, HIGH_RISK = ["A", "AB", "B1"], ["B2", "B3", "Carcinoma"]


def _scores(rng: np.random.Generator, y: np.ndarray) -> pd.DataFrame:
    data = {}
    for m in MARKERS:
        base = rng.gamma(shape=2.0, scale=40.0, size=len(y))
        shift = SIGNAL.get(m, 0) * y + rng.normal(0, 15, len(y))
        values = np.clip(base + shift, 0, 300).round()
        values[rng.random(len(y)) < 0.05] = np.nan  # some missing stains
        data[m] = values
    return pd.DataFrame(data)


def main(n: int = 110, seed: int = 2026) -> None:
    rng = np.random.default_rng(seed)

    y_stage = (rng.random(n) < 0.35).astype(int)
    stage = _scores(rng, y_stage)
    stage.insert(0, "CASE_ID", [f"SYN-{i:03d}" for i in range(1, n + 1)])
    stage["MASAOKA_BINARY"] = y_stage
    stage.to_excel("thymomas_with_all_epithelial_Hscores.xlsx", index=False)

    y_who = (rng.random(n) < 0.45).astype(int)
    who = _scores(rng, y_who)
    who.insert(0, "CASE_ID", [f"SYN-{i:03d}" for i in range(1, n + 1)])
    who["WHO_BINARY"] = y_who
    who["WHO_SUBTYPE"] = [rng.choice(HIGH_RISK if v else LOW_RISK) for v in y_who]
    who.to_excel("thymomas_WHO_with_subtype.xlsx", index=False)
    print(f"Wrote 2 synthetic files with {n} cases each (not real patients).")


if __name__ == "__main__":
    main()
