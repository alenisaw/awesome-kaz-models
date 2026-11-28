#!/usr/bin/env python3
"""Build the current descriptive snapshot of the canonical Kazakh model catalog."""

import argparse
import csv
from collections import Counter
import hashlib
import io
import json
from pathlib import Path

import yaml


ANALYSIS = Path(__file__).resolve().parent
CATALOG = ANALYSIS.parent / "data" / "models.yaml"
OUTPUT = ANALYSIS / "current"
KINDS = {
    "task_score": "Numerical task score or baseline difference",
    "evaluation_objective": "Evaluation loss or perplexity only",
    "training_objective": "Training objective only",
    "resource_metric": "Resource measurement only",
    "context_only": "Context or qualitative claim only",
    "no_summary": "No metric summary in the catalog",
}


def catalog_rows(models):
    rows = []
    for model in sorted(models, key=lambda m: m["id"]):
        model_id = model["id"]
        metrics = model.get("metrics") or {}
        summary = metrics.get("summary") or ""
        kind = metrics.get("evidence_kind")
        comparison_source = metrics.get("comparison_source") or ""
        if summary:
            if kind not in KINDS or kind == "no_summary":
                raise ValueError(f"{model_id}: set metrics.evidence_kind for the nonempty summary (see analysis/README.md)")
            provenance = metrics.get("provenance", "source_reported")
            if provenance not in {"source_reported", "comparison_report"}:
                raise ValueError(f"{model_id}: unsupported metrics.provenance")
            if provenance == "comparison_report" and not comparison_source.startswith(("https://", "http://")):
                raise ValueError(f"{model_id}: cite the comparison in metrics.comparison_source")
        else:
            if kind or metrics.get("provenance") or comparison_source:
                raise ValueError(f"{model_id}: evidence metadata requires a nonempty metrics.summary")
            kind = "no_summary"
            provenance = "unavailable"
        rows.append({
            "id": model["id"],
            "name": model["name"],
            "section": model["section"],
            "tasks": " | ".join(model["tasks"]),
            "access": model["access"],
            "license": model["license"],
            "released": model["released"],
            "last_verified": str(model.get("last_verified") or ""),
            "training_datasets": " | ".join((model.get("training") or {}).get("datasets") or []),
            "evidence_kind": kind,
            "provenance": provenance,
            "metric_summary": summary,
            "model_url": model["links"]["model"],
            "paper_url": model["links"].get("paper") or "",
            "comparison_source": comparison_source,
        })
    return rows


def csv_output(rows):
    output = io.StringIO(newline="")
    writer = csv.DictWriter(output, fieldnames=list(rows[0]), lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    return output.getvalue()


def summary_counts(rows, field):
    return dict(sorted(Counter(row[field] for row in rows).items()))


def make_summary(rows, models, catalog_bytes):
    evidence = Counter(row["evidence_kind"] for row in rows)
    task_counts = Counter(task for model in models for task in set(model["tasks"]))
    scored = {row["id"] for row in rows if row["evidence_kind"] == "task_score"}
    task_score_counts = Counter(task for model in models if model["id"] in scored for task in set(model["tasks"]))
    years = Counter(str(row["released"])[:4] if row["released"] != "Unknown" else "Unknown" for row in rows)
    documented = sum(bool(row["training_datasets"]) for row in rows)
    return {
        "catalog_sha256": hashlib.sha256(catalog_bytes).hexdigest(),
        "latest_catalog_verification": max(row["last_verified"] for row in rows) or None,
        "families": len(rows),
        "with_training_datasets": documented,
        "with_training_datasets_percent": round(100 * documented / len(rows), 1),
        "sections": summary_counts(rows, "section"),
        "tasks": {
            task: {"families": task_counts[task], "with_task_score": task_score_counts[task]}
            for task in sorted(task_counts, key=lambda task: (-task_counts[task], task))
        },
        "access": summary_counts(rows, "access"),
        "release_years": dict(sorted(years.items())),
        "evidence_kind": {kind: evidence[kind] for kind in KINDS},
        "provenance": summary_counts(rows, "provenance"),
    }


def current_report(summary, rows):
    n = summary["families"]
    latest = summary["latest_catalog_verification"] or "unspecified"
    lines = [
        "# Current catalog snapshot",
        "",
        f"**{n} model families**. The latest verification recorded on an individual catalog row "
        f"is **{latest}**. Each family counts once, including "
        "families with several checkpoints.",
        "",
        "Open [the filterable catalog](catalog.csv) to select a task, access mode, evidence type "
        "or source. The [machine-readable summary](summary.json) identifies the exact registry by SHA-256.",
        "",
        "| Domain | Families | With a reported numerical task score |",
        "|---|---:|---:|",
    ]
    for domain, count in summary["sections"].items():
        scored = sum(row["evidence_kind"] == "task_score" and row["section"] == domain for row in rows)
        lines.append(f"| {domain} | {count} | {scored} |")
    lines.extend(["", "## Evidence in the catalog", "", "| Evidence | Families |", "|---|---:|"])
    for key, name in KINDS.items():
        lines.append(f"| {name} | {summary['evidence_kind'][key]} |")
    lines.extend([
        "",
        "These counts describe the content of the catalog's metric summaries. The snapshot "
        "reads source-reported results and runs no model inference. An empty summary can "
        "coexist with a score in a paper. See the [evidence definitions and review procedure](../README.md).",
        "",
        "## Training datasets",
        "",
        f"**{summary['with_training_datasets']}/{n} families ({summary['with_training_datasets_percent']:.1f}%)** "
        "name a dataset in the structured training field. Filter the CSV by `training_datasets` "
        "for the recorded dataset names. The field may be empty even when a model card describes its training corpus.",
        "",
        "## Tasks with the most families",
        "",
        "Families can have several tasks. The coverage column counts families with a task score "
        "anywhere in their catalog summary. A multitask family may lack a score for the specific "
        "task listed here. The JSON includes all task labels.",
        "",
        "| Catalog task | Families | Families with a task score |",
        "|---|---:|---:|",
    ])
    for task, counts in list(summary["tasks"].items())[:10]:
        lines.append(f"| {task} | {counts['families']} | {counts['with_task_score']} |")
    lines.extend([
        "",
        "## Releases and access",
        "",
        "| Release year | Families |",
        "|---|---:|",
    ])
    for year, count in summary["release_years"].items():
        lines.append(f"| {year} | {count} |")
    lines.extend(["", "| Weight access | Families |", "|---|---:|"])
    for access, count in summary["access"].items():
        lines.append(f"| {access} | {count} |")
    lines.extend(["", "[Historical August benchmark comparisons](../2026-08-23.md)", ""])
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="check committed output without writing files")
    args = parser.parse_args()
    source = CATALOG.read_bytes()
    models = yaml.safe_load(source)["models"]
    try:
        rows = catalog_rows(models)
    except ValueError as exc:
        parser.exit(1, f"{exc}\n")
    summary = make_summary(rows, models, source)
    outputs = {
        "catalog.csv": csv_output(rows),
        "summary.json": json.dumps(summary, indent=2, ensure_ascii=False) + "\n",
        "README.md": current_report(summary, rows),
    }
    if not args.check:
        OUTPUT.mkdir(exist_ok=True)
    stale = []
    for filename, content in outputs.items():
        path = OUTPUT / filename
        data = content.encode("utf-8")
        if args.check:
            if not path.is_file() or path.read_bytes() != data:
                stale.append(filename)
        else:
            path.write_bytes(data)
    if stale:
        parser.exit(1, f"Stale analysis/current files: {', '.join(stale)}. Run python analysis/analyze_models.py\n")
    print(f"Current snapshot covers {summary['families']} model families.")


if __name__ == "__main__":
    main()
