"""Clean and analyse EPA soil-metal measurements.

The script requires explicit column mappings in config.json. It deliberately
does not calculate EDI, HQ/THQ or CR because exposure inputs are not supplied
by soil concentration measurements alone.
"""
from pathlib import Path
import json
import itertools
import warnings

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats

ROOT = Path(__file__).resolve().parents[1]
CONFIG_PATH = ROOT / "config.json"

def load_config():
    with CONFIG_PATH.open(encoding="utf-8") as handle:
        return json.load(handle)

def load_workbook(config):
    path = ROOT / config["workbook"]
    if not path.exists():
        raise FileNotFoundError(
            f"Workbook not found: {path}\n"
            "Download the EPA workbook and save it at the path specified in config.json."
        )
    return pd.read_excel(path, sheet_name=config.get("sheet_name", 0))

def clean_data(raw, config):
    mapping = config["column_map"]
    required = {"group", "Pb"}
    missing_required = [key for key in required if not mapping.get(key)]
    if missing_required:
        raise ValueError(
            "Set these required mappings in config.json: "
            + ", ".join(missing_required)
        )

    selected = {}
    for standard_name, raw_name in mapping.items():
        if raw_name is None:
            continue
        if raw_name not in raw.columns:
            raise KeyError(
                f"Configured column {raw_name!r} for {standard_name!r} "
                f"was not found. Run scripts/inspect_workbook.py and update config.json."
            )
        selected[standard_name] = raw[raw_name]

    data = pd.DataFrame(selected)
    data["group"] = data["group"].astype("string").str.strip()
    group_lookup = {
        str(key).strip().lower(): value
        for key, value in config.get("group_map", {}).items()
    }
    data["group"] = data["group"].map(
        lambda value: group_lookup.get(str(value).lower(), value)
    )

    metal_columns = [column for column in data.columns if column not in {"group", "sample_id"}]
    for column in metal_columns:
        data[column] = pd.to_numeric(data[column], errors="coerce")

    data = data.dropna(subset=["group", "Pb"]).copy()
    data = data[data["Pb"] >= 0].copy()
    data["group"] = data["group"].astype(str)

    if "sample_id" not in data.columns:
        data.insert(0, "sample_id", [f"sample_{i:04d}" for i in range(1, len(data) + 1)])

    return data

def save_descriptive_summary(data, out_dir):
    summary = (
        data.groupby("group")["Pb"]
        .agg(
            n="count",
            mean="mean",
            median="median",
            sd="std",
            minimum="min",
            q1=lambda x: x.quantile(0.25),
            q3=lambda x: x.quantile(0.75),
            maximum="max",
        )
        .reset_index()
    )
    summary.to_csv(out_dir / "tables" / "pb_summary_by_group.csv", index=False)
    return summary

def run_group_tests(data, out_dir):
    groups = [
        values["Pb"].dropna().to_numpy()
        for _, values in data.groupby("group")
        if values["Pb"].notna().sum() >= 2
    ]
    names = [
        name for name, values in data.groupby("group")
        if values["Pb"].notna().sum() >= 2
    ]

    if len(groups) < 2:
        return None, pd.DataFrame()

    kw = stats.kruskal(*groups)
    kw_table = pd.DataFrame([{
        "test": "Kruskal-Wallis",
        "groups": "; ".join(names),
        "statistic": kw.statistic,
        "p_value": kw.pvalue,
        "interpretation_note": "Exploratory; check independence and sampling design."
    }])
    kw_table.to_csv(out_dir / "tables" / "kruskal_wallis_test.csv", index=False)

    pairwise = []
    raw_p = []
    for (name_a, a), (name_b, b) in itertools.combinations(zip(names, groups), 2):
        result = stats.mannwhitneyu(a, b, alternative="two-sided")
        pairwise.append({
            "group_1": name_a,
            "group_2": name_b,
            "u_statistic": result.statistic,
            "p_value": result.pvalue
        })
        raw_p.append(result.pvalue)

    # Holm step-down adjustment without requiring another package.
    order = np.argsort(raw_p)
    adjusted = np.empty(len(raw_p), dtype=float)
    running_max = 0.0
    m = len(raw_p)
    for rank, index in enumerate(order):
        candidate = min(1.0, (m - rank) * raw_p[index])
        running_max = max(running_max, candidate)
        adjusted[index] = running_max

    for row, p_adj in zip(pairwise, adjusted):
        row["p_holm"] = p_adj

    pairwise_df = pd.DataFrame(pairwise)
    pairwise_df.to_csv(out_dir / "tables" / "pairwise_mann_whitney.csv", index=False)
    return kw_table, pairwise_df

def save_screening_comparison(data, config, out_dir):
    threshold = float(config["screening_value_pb_mg_kg"])
    result = (
        data.assign(at_or_above_screening=data["Pb"] >= threshold)
        .groupby("group")["at_or_above_screening"]
        .agg(n="count", samples_at_or_above="sum", proportion_at_or_above="mean")
        .reset_index()
    )
    result["screening_comparator_mg_kg"] = threshold
    result["note"] = (
        "Screening comparison only; 400 mg/kg is context-specific to bare soil "
        "in areas where children play, not a universal safety threshold."
    )
    result.to_csv(out_dir / "tables" / "pb_screening_comparison.csv", index=False)
    return result

def save_correlations(data, out_dir):
    metals = [c for c in data.columns if c not in {"sample_id", "group"}]
    if len(metals) < 2:
        return None

    corr = data[metals].corr(method="spearman", min_periods=5)
    corr.to_csv(out_dir / "tables" / "spearman_correlations.csv")

    plt.figure(figsize=(9, 7))
    sns.heatmap(corr, annot=True, fmt=".2f", cmap="vlag", center=0, square=True)
    plt.title("Spearman correlations among measured soil metals")
    plt.tight_layout()
    plt.savefig(out_dir / "figures" / "metal_correlation_heatmap.png", dpi=300)
    plt.close()
    return corr

def make_figures(data, out_dir):
    sns.set_theme(style="whitegrid")
    order = list(data.groupby("group")["Pb"].median().sort_values().index)

    plt.figure(figsize=(9, 6))
    sns.boxplot(data=data, x="group", y="Pb", order=order, showfliers=False)
    sns.stripplot(
        data=data, x="group", y="Pb", order=order,
        color="black", alpha=0.45, size=3, jitter=0.18
    )
    plt.yscale("log")
    plt.xlabel("Sampling group")
    plt.ylabel("Lead concentration (mg/kg; log scale)")
    plt.title("Soil lead concentrations by sampling group")
    plt.tight_layout()
    plt.savefig(out_dir / "figures" / "pb_by_group.png", dpi=300)
    plt.close()

def write_report(data, summary, screening, out_dir):
    report = [
        "ENVIRONMENTAL SOIL METALS — ANALYSIS RUN",
        f"Number of analysed samples: {len(data)}",
        f"Sampling groups: {', '.join(sorted(data['group'].unique()))}",
        "",
        "Lead summary by group:",
        summary.to_string(index=False),
        "",
        "Screening comparison:",
        screening.to_string(index=False),
        "",
        "Interpretation caution:",
        "The 400 mg/kg comparator is context-specific and is not a universal",
        "safe/unsafe threshold. Concentration data alone do not establish dose",
        "or individual health risk. EDI, HQ/THQ and CR were not calculated.",
        "Check sample independence, duplicate handling, detection limits and",
        "the original workbook documentation before interpreting inferential tests."
    ]
    (out_dir / "analysis_report.txt").write_text("\n".join(report), encoding="utf-8")

def main():
    config = load_config()
    raw = load_workbook(config)
    data = clean_data(raw, config)

    processed_path = ROOT / config["output_clean_csv"]
    processed_path.parent.mkdir(parents=True, exist_ok=True)
    data.to_csv(processed_path, index=False)

    output = ROOT / "outputs"
    (output / "tables").mkdir(parents=True, exist_ok=True)
    (output / "figures").mkdir(parents=True, exist_ok=True)

    summary = save_descriptive_summary(data, output)
    _, pairwise = run_group_tests(data, output)
    screening = save_screening_comparison(data, config, output)
    make_figures(data, output)
    save_correlations(data, output)
    write_report(data, summary, screening, output)

    print(f"Analysis complete. Analysed {len(data)} samples.")
    print(f"Clean data: {processed_path}")
    print(f"Outputs: {output}")

if __name__ == "__main__":
    main()
