"""Deterministic, fictional data for notebook smoke tests; not benchmark data."""

import numpy as np
import pandas as pd


def bigmart_demo(n_rows=420, seed=42):
    rng = np.random.default_rng(seed)
    outlet = rng.integers(0, 3, n_rows)
    mrp = rng.uniform(35, 250, n_rows)
    weight = rng.uniform(4, 22, n_rows)
    weight[rng.random(n_rows) < 0.12] = np.nan
    size = rng.choice(["Small", "Medium", "High"], n_rows).astype(object)
    size[rng.random(n_rows) < 0.12] = np.nan
    return pd.DataFrame({
        "Item_Weight": weight,
        "Item_Visibility": rng.uniform(0.005, 0.23, n_rows),
        "Item_MRP": mrp,
        "Outlet_Establishment_Year": rng.choice([1985, 1999, 2007, 2009], n_rows),
        "Item_Fat_Content": rng.choice(["Low Fat", "Regular", "LF", "reg"], n_rows),
        "Item_Type": rng.choice(["Dairy", "Household", "Frozen Foods", "Snacks"], n_rows),
        "Outlet_Size": size,
        "Outlet_Location_Type": rng.choice(["Tier 1", "Tier 2", "Tier 3"], n_rows),
        "Outlet_Type": np.array(["Grocery Store", "Supermarket Type1", "Supermarket Type2"])[outlet],
        "Item_Outlet_Sales": (mrp * (5 + outlet * 2) + rng.normal(0, 180, n_rows)).clip(0).round(2),
    })


def heart_demo(n_rows=420, seed=42):
    rng = np.random.default_rng(seed)
    latent = rng.normal(size=n_rows)
    frame = pd.DataFrame({
        "age": rng.integers(29, 80, n_rows),
        "sex": rng.integers(0, 2, n_rows),
        "cp": rng.integers(0, 4, n_rows),
        "trestbps": rng.integers(95, 180, n_rows),
        "chol": rng.integers(130, 335, n_rows),
        "fbs": rng.integers(0, 2, n_rows),
        "restecg": rng.integers(0, 3, n_rows),
        "thalach": rng.integers(85, 200, n_rows),
        "exang": rng.integers(0, 2, n_rows),
        "oldpeak": np.abs(latent + rng.normal(0, 0.4, n_rows)),
        "slope": rng.integers(0, 3, n_rows),
        "ca": rng.integers(0, 4, n_rows).astype(float),
        "thal": rng.integers(1, 4, n_rows),
    })
    frame.loc[rng.random(n_rows) < 0.07, "ca"] = np.nan
    # Arbitrary tutorial-only label; it does not encode a medical rule.
    frame["target"] = (latent + rng.normal(0, 0.6, n_rows) + 0.65 * (frame["cp"] == 1) > 0).astype(int)
    return frame
