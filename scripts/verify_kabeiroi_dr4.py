#!/usr/bin/env python3
"""Kabeiroi Initiative, LLC ? Automated Star-Tracker Catalog Verification Suite."""
import sqlite3, struct, sys
from pathlib import Path
import numpy as np
import pandas as pd

def verify_catalog(base_prefix: str) -> None:
    p_pq = Path(f"{base_prefix}.parquet")
    p_sq = Path(f"{base_prefix}.sqlite")
    p_bn = Path(f"{base_prefix}.bin")

    df = pd.read_parquet(p_pq)
    assert len(df) > 0, "Empty Parquet catalog"
    assert df["source_id"].is_unique, "Duplicate source_id detected"
    assert not df[["ra", "dec", "ux", "uy", "uz", "phot_g_mean_mag", "bp_rp"]].isna().any().any(), "NaN values found"

    norms = np.sqrt(df["ux"]**2 + df["uy"]**2 + df["uz"]**2)
    max_norm_err = float(np.max(np.abs(norms - 1.0)))
    assert max_norm_err < 1e-6, f"Unit vector norm drift: {max_norm_err}"

    if "ruwe" in df.columns:
        assert float(df["ruwe"].max()) <= 1.25, "RUWE threshold violated"

    with sqlite3.connect(p_sq) as conn:
        sq_count = conn.execute("SELECT COUNT(*) FROM stars").fetchone()[0]
    assert sq_count == len(df), f"SQLite count mismatch: {sq_count} != {len(df)}"

    if p_bn.exists():
        expected_bytes = len(df) * 28
        actual_bytes = p_bn.stat().st_size
        assert actual_bytes == expected_bytes, f"Binary size mismatch: {actual_bytes} != {expected_bytes}"
        rec = struct.Struct("<Qfffff")
        sid0, ux0, uy0, uz0, g0, bprp0 = rec.unpack(p_bn.read_bytes()[:28])
        assert sid0 == int(df.iloc[0]["source_id"]), "Binary header source_id mismatch"

    print(f"[PASS] {base_prefix}: {len(df):,} stars verified (max unit-norm error: {max_norm_err:.2e})")

if __name__ == "__main__":
    target = sys.argv[1] if len(sys.argv) > 1 else "data/star_tracker/gaiadr4/gaiadr4_tier1_cubesat_j2027"
    verify_catalog(target)
