# Kazakh model catalog analysis

[Browse the current snapshot](current/README.md) for counts by domain, release year and evidence type. The [filterable CSV](current/catalog.csv) contains one row per catalog family with the reported result, release, task, access, training datasets and provenance. [Download the summary as JSON](current/summary.json).

[Read the August 2026 analysis](2026-08-23.md) for the original ASR, TTS, MT, KazMMLU and KazCulture comparisons. The tables and figures in that report use the catalog and sources available on 23 August 2026.

## Rebuild the current snapshot

Run from the repository root with Python 3 and PyYAML installed.

```bash
python analysis/analyze_models.py
python analysis/analyze_models.py --check
```

The generator reads [the canonical catalog](../data/models.yaml). It records a SHA-256 digest of the input catalog and the latest recorded verification date. Changing the wall clock leaves the output unchanged. The latest date belongs to individual records; consult the CSV for the date on the family you use.

Review `metrics.evidence_kind` alongside every nonempty `metrics.summary` in the catalog. When the result comes from an external comparison, also set `metrics.provenance: comparison_report` and provide the URL in `metrics.comparison_source`. Provenance otherwise defaults to `source_reported`. Leave these fields unset on entries without a summary. CI identifies missing or invalid evidence categories by family ID and compares all generated outputs byte for byte. An omitted summary means this field contains no evidence. Additional results can exist in a paper or in the historical comparison tables.

## Evidence categories

| Category | What qualifies |
|---|---|
| `task_score` | A numerical measure of task quality or a numerical change from a baseline, including WER, F1, listening scores and benchmark accuracy. |
| `evaluation_objective` | A numerical evaluation loss or reported perplexity when the summary gives no downstream task score. |
| `training_objective` | Training loss or comparable optimization diagnostics without an evaluation result. |
| `resource_metric` | Size, latency or throughput measurements without a task score. |
| `context_only` | A training recipe, named benchmark or qualitative claim without a numerical performance result. |
| `no_summary` | The catalog has no metric summary for this family. Generated automatically. |

A row containing several types is assigned the task score first, then the most informative remaining category. For example, a card reporting both WER and latency contributes one family to task-score coverage. The CSV retains the full summary for interpretation. `source_reported` describes information quoted from a card, paper or project. `comparison_report` identifies results quoted from an external evaluation of the named family. Reading a published number does not reproduce the experiment. Compare scores only when dataset, split, normalization, decoding and metric match.
