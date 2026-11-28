# Current catalog snapshot

**128 model families**. The latest verification recorded on an individual catalog row is **2026-11-28**. Each family counts once, including families with several checkpoints.

Open [the filterable catalog](catalog.csv) to select a task, access mode, evidence type or source. The [machine-readable summary](summary.json) identifies the exact registry by SHA-256.

| Domain | Families | With a reported numerical task score |
|---|---:|---:|
| Speech and audio | 41 | 24 |
| Text, NLP, and LLM | 77 | 22 |
| Vision, OCR, and multimodal | 10 | 7 |

## Evidence in the catalog

| Evidence | Families |
|---|---:|
| Numerical task score or baseline difference | 53 |
| Evaluation loss or perplexity only | 4 |
| Training objective only | 1 |
| Resource measurement only | 2 |
| Context or qualitative claim only | 6 |
| No metric summary in the catalog | 62 |

These counts describe the content of the catalog's metric summaries. The snapshot reads source-reported results and runs no model inference. An empty summary can coexist with a score in a paper. See the [evidence definitions and review procedure](../README.md).

## Training datasets

**55/128 families (43.0%)** name a dataset in the structured training field. Filter the CSV by `training_datasets` for the recorded dataset names. The field may be empty even when a model card describes its training corpus.

## Tasks with the most families

Families can have several tasks. The coverage column counts families with a task score anywhere in their catalog summary. A multitask family may lack a score for the specific task listed here. The JSON includes all task labels.

| Catalog task | Families | Families with a task score |
|---|---:|---:|
| Automatic speech recognition | 22 | 15 |
| Large language model | 16 | 6 |
| Text-to-speech | 16 | 7 |
| Embeddings / dense retrieval | 12 | 6 |
| Instruction following | 10 | 5 |
| Machine translation | 10 | 1 |
| Question answering | 7 | 0 |
| Text classification | 7 | 4 |
| OCR | 6 | 5 |
| Masked language modelling / encoder | 5 | 0 |

## Releases and access

| Release year | Families |
|---|---:|
| 2014 | 1 |
| 2018 | 1 |
| 2020 | 1 |
| 2021 | 3 |
| 2022 | 2 |
| 2023 | 12 |
| 2024 | 11 |
| 2025 | 21 |
| 2026 | 74 |
| Unknown | 2 |

| Weight access | Families |
|---|---:|
| gated | 22 |
| open | 106 |

[Historical August benchmark comparisons](../2026-08-23.md)
