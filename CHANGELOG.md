# Changelog

This changelog starts from the repository's initial curated release.

## 2026-11-28 — New releases and training data verification

### Added

- [GigaAM Multilingual v2](https://huggingface.co/ai-sage/GigaAM-Multilingual-v2), a 21-language RNN-T release with Kazakh WER reported separately for full-context and streaming recognition.
- [TilType AI 1.8.1](https://huggingface.co/andkz/TilType-AI-1.8.1), a trilingual autocomplete model distributed with FP16 weights, a tokenizer, a WebAssembly runtime and a Kazakh completion example.

### Changed

- Corrected access, parameter count and evaluation results for Qwen3-ASR-0.6B Kazakh. The entry now distinguishes training utterances from WER/CER on KSC2 and Alfarabi STT.
- Identified the required base checkpoint and adapter-only download for PolynomeAI's Llama 3.1 8B kk-ru.
- Linked training datasets for TurkicOCR, Kazakh TrOCR, Kaz-RoBERTa Conversational, Whisper Turbo KSC2 and Tilmash. Clarified KazParC's role as the text source for Kazakh TrOCR and separated the translation training data from FLoRes evaluation for Tilmash.
- Added the evaluation scope to the OCR results for TurkicOCR, Kazakh TrOCR and Darmm OCR VL-3B, including the distinction between line crops and detected or full pages.
- Published a [current catalog analysis](analysis/current/README.md) with searchable model, training-set and evidence fields. The [August comparisons](analysis/2026-08-23.md) retain their original scope.

## 2026-11-26 — Late-November 2026 models addition pass

### Added

- Added **ISSAI Qwen3.5 4B Kazakh (OptimizedTokenizer)** (`issai-qwen3-5-4b-kazakh-optimized-tokenizer`): ISSAI's updated 4B Kazakh/Russian/English model with a continued BPE tokenizer (+16k kk/ru merges, 1.98x fewer Kazakh tokens) and 8.4B-token continued pretraining.
- Added **Qolda-AVL 5B (OptimizedTokenizer)** (`qolda-avl-5b-optimized-tokenizer`): updated tri-modal audio-vision-language model pairing the OptimizedTokenizer Qwen3.5-4B chat backbone with a 4x-compressed Whisper audio connector and audio-only LoRA.
- Added **Tynda-TTS-kk** (`tynda-tts-kk`): five-speaker Kazakh text-to-speech fine-tune of Kyutai Pocket TTS on KazakhTTS2 by Raushan Baisalova.
- Added **Turkic Line Detector (YOLO11s)** (`turkic-line-detector-yolo11s`): AGPL-3.0 single-class text-line detector trained from scratch across nine Turkic languages (including Kazakh) by Nazarbayev University researchers.
- Added **e5-kz-skills** (`e5-kz-skills`), **rerank-kz-skills** (`rerank-kz-skills`), and **align-ce-kz** (`align-ce-kz`): trilingual (`kk/ru/en`) bi-encoder and cross-encoder rerankers for Kazakhstan labor-market skill matching (Enbek/hh.kz to ESCO) and university curriculum alignment (EPVO) by Fralet.
- Added **Kazakh Profanity Classifier (KazRoBERTa, Yerdauit)** (`kazakh-profanity-kazroberta`) and **Kazakh Profanity Detection (XLM-R, karlygaw)** (`karlygaw-kazakh-profanity-xlmr`): two open profanity classifiers trained on KazSAnDRA reviews for Kazakh and mixed Kazakh-Russian moderation.

## 2026-11-16 — Mid-November models addition & dynamic badge update

### Added

- Added **Adilet Search Reranker (mMiniLMv2)** (`adilet-reranker-mminilm-ru-kk`): multilingual cross-encoder reranker for Russian and Kazakh legislation fine-tuned by Ronen (qb2k) for the Adilet Search legal engine.
- Added **Kazakh Profanity Classifier (XLM-R)** (`kazakh-profanity-xlmr`): binary profanity and toxicity classifier across Kazakh/Russian Cyrillic and Latin text by kgedt, trained on hand-annotated KazSAnDRA data (test F1 0.962).
- Added **Saq Bol v3 (Scam Detector)** (`saq-bol-v3`): binary scam and financial fraud classifier for Kazakhstan communications (SMS, messaging, calls) fine-tuned from multilingual-e5-large by team tryHard.
- Added **Qwen2.5-7B-Instruct KazSTEM LoRA** (`qwen2-5-7b-instruct-kazstem-lora`): domain LoRA adapter for Qwen2.5-7B-Instruct trained on Kazakh school STEM questions (+18.1 accuracy improvement) by Sanim.

### Changed

- Updated `scripts/generate_readme.py` to dynamically reflect the latest catalog verification date in the "Last verified" badge.

## 2026-11-11 — November 2026 models addition pass

### Added

- Added **BGE-M3 Kazakh (16k, trimmed)** (`bge-m3-kaz-16384`): vocabulary-trimmed variant of BAAI/bge-m3 optimized for Kazakh by AlphaEdgeAI (42.1% parameter reduction, 16k context, 328.5M params).
- Added **Qazwen-2B** (`qazwen-2b`): instruction-tuned Kazakh language model adapter on Qwen3.5-2B trained by Abai Kazakh National Pedagogical University.
- Added **LFM3-1.7B-Kazakh** (`lfm3-1-7b-kazakh`): first Kazakh fine-tune of Liquid AI's Liquid Foundation Model (LFM3-1.7B) dynamical non-transformer architecture by RedBullet12.
- Added **k5 Kazakh VoxCPM2** (`k5-kazakh-voxcpm2`): commercially usable, tokenizer-free autoregressive diffusion TTS model fine-tuned from VoxCPM2 (2B, Apache-2.0) by Alibi Serikbay on ~248h studio Kazakh speech (~0.1s to first audio).
- Added **Qwen3-ASR-0.6B Kazakh** (`qwen3-asr-0-6b-kazakh`): compact 600M speech recognition model fine-tuned from Qwen3-ASR by ai4kazakh across ~960k Kazakh speech utterances.

## 2026-11-04 — Late Fall 2026 models addition pass

### Added

- Added **k5 Kazakh-Russian STT (streaming, 600M)** (`k5-kazakh-russian-stt`): streaming Conformer-CTC speech recognition model fine-tuned by Alibi Serikbay from GigaAM-Multilingual on 2,364 hours of speech with KenLM and inverse text normalization (FLEURS kk WER 9.14%).
- Added **k5 Kazakh OmniVoice** (`k5-kazakh-omnivoice`): zero-shot text-to-speech and voice cloning model for Kazakh and Russian fine-tuned by Alibi Serikbay from OmniVoice (diffusion LM on Qwen3-0.6B) on KazakhTTS2 and KazEmoTTS.
- Added **Kokoro TTS Kazakh (km_m1)** (`kokoro-tts-kazakh`): lightweight 82M single-speaker Kazakh text-to-speech model built by TilLabs (Mambetaly, Sultanbekov, Balakhazy) on ISSAI KazakhTTS2, running real-time on CPU (16.4% held-out WER).
- Added **Nemotron-3.5-Transcribe-kk-v2** (`nemotron-transcribe-kk-v2`): Kazakh speech recognition fine-tune of NVIDIA Nemotron-3.5-Transcribe-30B-A4B MoE by Sherkhan243, producing punctuated and cased transcripts (FLEURS kk WER 8.51%, KSC2 test WER 14.34%).
- Added **Qwen3-1.7B Kazakh Text-to-SQL (GRPO)** (`qwen3-kazakh-text-to-sql`): Kazakh natural language to SQLite query translation model by Rakhat Masat, trained via a 3-stage curriculum (SFT -> DPO -> GRPO with execution reward).
- Added **KazRoBERTa Spelling Detector** (`kazroberta-spelling-detector`): token classification model for orthographic error detection in Kazakh text by Daniyar (Turan Text Corrector, test F1 87.7% on misspelled words).
- Added **Yandex-8B-WMT26** (`yandex-8b-wmt26`): 8B causal language model fine-tuned by Yandex for the WMT26 General MT shared task constrained track, translating English into Kazakh, Russian, Belarusian, and Armenian.

## 2026-10-04 — Fall 2026 models addition pass

### Added

- Added **Kazakh Trilingual GLiNER** (`kazakh-trilingual-gliner`): open-vocabulary zero-shot NER model (DeBERTa-v3 backbone, ~209M) fine-tuned by Ardak Shalkar on KazNERD and academic inquiries (90.0% micro F1).
- Added **Darmm Chat Kazakh 8B** (`darmm-chat-kazakh-8b`): QLoRA conversational assistant for Kazakh fine-tuned from Qwen3-8B on 105k instruction pairs.
- Added **Darmm Embed Kazakh v2** (`darmm-embed-kazakh-v2`): second-generation dense retrieval and semantic search model fine-tuned from BAAI/bge-m3 on 373k Kazakh pairs.
- Added **Kazakh-Russian Mixed STT** (`kazakh-russian-mixed-stt`): bilingual speech-to-text model by Alibi Serikbay built on Wav2Vec2 + CTC + KenLM for telephony and code-switched conversational speech.
- Added **Darmm Kazakh OCR VL-3B** (`darmm-ocr-kazakh-vl-3b`): end-to-end vision-language OCR model fine-tuned from Qwen2.5-VL-3B-Instruct for printed Kazakh Cyrillic document pages and text crops.

## 2026-08-28 — Apertium-kaz morphological transducer

### Added

- Added **Apertium Kazakh morphological transducer (apertium-kaz)** to the Text, NLP, and LLM section: open GPL-3.0 rule-based finite-state morphological analyzer, generator, and constraint-grammar POS tagger with 22K+ lexical stems, published at LREC 2014 by Washington, Salimzyanov, and Tyers.

## 2026-08-24 — Qolda & Qolda-AVL paper publications & authors pass

### Changed

- Added full author attributions and linked peer-reviewed papers for **Qolda**
  (IEEE Access) and **Qolda-AVL** (MDPI Big Data and Cognitive Computing)
  following author submission ([#2](https://github.com/alenisaw/awesome-kaz-models/issues/2)).

## 2026-08-23 — GigaAM, Sherkala benchmarks & TTS metrics pass

### Added

- Added **Sherkala-Chat 8B**, the gated Kazakh-primary Llama 3.1 adaptation
  continued-pretrained on 45.3B multilingual tokens and instruction/safety
  aligned for Kazakhstan.
- Added **GigaAM Multilingual**, the open MIT-licensed 220M/600M Conformer
  speech-foundation and CTC ASR family for Russian, English, Kazakh, Kyrgyz,
  and Uzbek. The entry records its July 2026 public artifact date, Kazakh
  training mix, and directly reported Kazakh WER on Common Voice, FLEURS,
  and the authors' internal test set.
- Added a protocol-labelled CSV and separate KazMMLU/KazCulture comparison
  plots covering the KazMMLU benchmark paper, Sherkala report, Qolda family,
  and Qwen3.5 model-card evaluations.

### Changed

- Recorded the public KazMMLU/KazCulture values for Qolda, Qolda-AVL,
  Qwen3.5 Kazakh, KazLLM 1.0, and Irbis-7B in their catalog metric summaries.
- Added the previously omitted Qwen3.5 9B base/adapted results and kept
  incompatible prompt/reasoning protocols in separate plot panels.
- Added paper-reported MOS and related quality measures for KazakhTTS,
  TurkicTTS, and KazEmoTTS. The summaries explicitly limit comparisons to
  their original evaluation protocols; the three studies do not constitute a
  shared leaderboard.
- Replaced the dynamic contrib.rocks widget with static contributor cards linking
  directly to contributors' LinkedIn profiles.

## 2026-08-22 — Re-verification pass: 9 models added, 12 stale fields corrected

### Added

- Added 9 newly-verified Kazakh models across speech and NLP:
  - 8 speech fine-tunes: Chatterbox, CosyVoice3, Qwen3-TTS, VoxCPM, and
    IndexTTS2 Kazakh adaptations, plus 3 new ASR fine-tunes.
  - 1 NLP model: **SozKZ NLLB-1B Kazakh GEC**, Facebook NLLB-200-1.3B
    fine-tuned for Kazakh grammatical error correction in a two-stage pipeline.

### Changed

- Full re-verification pass across all existing entries against primary
  sources (Hugging Face API, GitHub):
  - Corrected 12 stale fields: 9 models whose access flipped from open to
    gated (including the stukenov/SozKZ collection), 2 license corrections,
    1 parameter count correction, and 2 storage-size corrections.
  - Replaced dead preprint paper link for `kaz-image-captioning` with the
    peer-reviewed IEEE EMBC publication.
  - Reconsidered the SozKZ OmniAudio flagship checkpoint vs. larger variants;
    retained the documented 70M checkpoint.

### Watchlist

- Expanded Watchlist from 2 to 5 entries with 3 models that have real
  downloadable weights but insufficient documentation to verify against
  inclusion criteria: **Darmm Kazakh Cyrillic OCR**, **Kazakh HTR model**,
  and **TilQazyna Kazakh morphology (Qwen LoRA)**.

## 2026-08-21 — README redesign, Estimin3n added

### Changed — README presentation redesign

Full rebuild of the README/visualization presentation, mirroring the
sister repository's (awesome-kaz-datasets) 2026-08-20 redesign so the two
catalogs read as one family:

- Header made compact: the Kazakhstan flag sits either side of the `<h1>`
  title instead of a full-width banner image above it; the long Background
  narrative was cut down and the heading renamed to About, matching the
  sister repo.
- Added a reciprocal callout linking to
  [awesome-kaz-datasets](https://github.com/Allessyer/awesome-kaz-datasets)
  under the nav links.
- The separate "Model landscape" heading was dropped — its growth chart now
  sits directly in About, with a one-line caption instead of a heading and a
  wall-of-text "Models per task" chip list.
- Badges trimmed to Stars / Models / Open weights / Last verified (dropped
  the License badge from the top; License stays as its own section at the
  bottom).
- `overview_dashboard.svg` and the three per-section `*_overview.svg`
  stat-tile images, plus the dense name-in-cell release calendars, were
  removed. `scripts/generate_visualizations.py` now generates compact year x
  month release **heatmaps** (`nlp_release_heatmap`, `speech_release_heatmap`,
  `cv_release_heatmap`) using the same palette/legend design as the sister
  repo, though they are not yet embedded in a README section (matching the
  sister repo's current state).
- Model tables restructured to `ID | Released | Model | Task | Description |
  Storage | Parameters`: a stable per-section row number added; author moved
  under the model name (organization/affiliation dropped from display except
  when there's no named author); task tags broken out into their own column;
  license dropped from the visible table (stays recorded in
  `data/models.yaml`); the old combined "Properties" cell split into
  `Storage` (checkpoint download size — a new `storage` field in
  `data/models.yaml`) and `Parameters` (parameter count + architecture/base,
  as before).
- The three per-section abbreviation glossaries consolidated into one
  Abbreviations section near the bottom.
- Removed the "Inclusion and maintenance" section — its exclusion criteria
  were a shorter preview of the same rules already spelled out in
  [CONTRIBUTING.md](CONTRIBUTING.md), which About already links to.
- Removed the "Acknowledgements" section (the two catalogs are maintained
  together now, not "inspired by").
- Added a Contributors section (contrib.rocks avatar grid) above License.

### Added

- **Estimin3n** (`govnejri/Estimin3n`) — Gemma 3n audio-text-to-text LoRA
  fine-tune for Kazakh speech transcription and Kazakh/Russian conversational
  response generation, trained on a custom Kazakh audio corpus and KazMMLU;
  ≈8B params, 15.7 GB, open (Gemma license). `released` uses the HF
  `createdAt` date (2025-09-22), not the later `lastModified`.

## 2026-08-20 — Watchlist verification pass + license

### Added

- **AIT-ASR** (`nur-dev/ait-asr`) — Whisper-small fine-tune for Kazakh ASR,
  trained on farabi-lab/kazakh-stt (≈204k pairs); 17.10% WER on Kazakh FLEURS,
  36.05% WER on ISSAI KSC2 in-domain. Moved from Watchlist after confirming
  the gated repo has real weights, a stated base model, training dataset, and
  reported metrics.
- **MMS-TTS Kazakh** (`facebook/mms-tts-kaz`) — per-language Kazakh VITS
  checkpoint from Meta's MMS project. Moved from Watchlist after confirming
  the repo is public (non-gated) with real weights, a CC-BY-NC-4.0 license,
  and a linked paper (arXiv:2305.13516). Classified tier B, not A: MMS's
  1,000+-language scope means Kazakh-specific training-data volume isn't
  independently isolated from the shared pipeline.

### Watchlist

- **AIT-Syn Kazakh TTS** (`nur-dev/ait-syn-4L`) reason sharpened: the model is
  real (indexed with a full technical README via third-party search), but
  unlike the org's other gated repos, it currently returns HTTP 401 for
  anonymous access at both the API and page level, so it could not be
  independently re-verified this pass and stays in the Watchlist.
- Söyle and the Tencent Kazakh 7B Adapter retained unchanged — their issue is
  the absence of public weights, not unverified metadata.

### Infrastructure

- Added a top-level `LICENSE` badge, nav link, and closing README section
  pointing to the existing MIT `LICENSE` file (catalog content only; linked
  models keep their own licenses).

## 2026-08-19 — Initial curated release

### Added

70 curated model families, built from a large research pass and follow-up gap audit
(≈100 audited candidates across Text/NLP/LLM, Speech, and Vision/OCR/multimodal)
that was independently re-verified against primary sources — mostly the
Hugging Face API (`createdAt`, `cardData.license`, tags) and official GitHub
repository READMEs — rather than accepted at face value.

By section:

- **Text, NLP, and LLM** — 43 models (foundation encoders/LLMs, task
  fine-tunes for NER/QA/sentiment/classification/transliteration/GEC,
  embeddings/retrieval models, and machine translation).
- **Speech and audio** — 20 models (ASR, TTS, keyword spotting/language ID,
  target-speaker ASR).
- **Vision, OCR, and multimodal** — 7 models (OCR, image captioning,
  vision-language, audio-vision-language, text-to-image).

Candidates were moved to the [Watchlist](README.md#watchlist--announced-resources)
only where real projects exist without a currently downloadable model (e.g. Söyle,
whose only linked Hugging Face model returns 404) or where primary-source
verification is pending (e.g. AIT-ASR, Tencent LoRA, facebook/mms-tts-kaz).
Helsinki-NLP/OPUS was confirmed as a general 23-language Turkic mixture failing
the Tier B dedicated threshold and excluded per policy.

### Major normalization decisions

- **Family-level deduplication.** Quantizations, GGUF/AWQ/GPTQ conversions,
  and ONNX exports of an already-listed checkpoint are not separate entries
  (e.g. TurkicOCR-SVTRv2-B's ONNX FP32/INT8 mirrors, KazLLM's GGUF mirrors,
  FogGen's GGUF mirrors). Base/instruct and base/task-finetune pairs *are*
  kept as separate entries when the additional training creates a real new
  capability (e.g. RoBERTa Large KazQAD → RoBERTa Large KazQAD Informatics).
- **Generic multilingual exclusion.** No entries for mBERT, XLM-R, mT5,
  vanilla Whisper, NLLB-200, or similar foundations on their own; they appear
  only as `base_model` metadata on Kazakh-specific adaptations already in the
  catalog (e.g. mBERT under several sentiment/QA fine-tunes).
- **Corrected release dates.** Several entries' `released` date was moved off
  a Hugging Face "last modified" timestamp or a paper submission date onto
  the actual first-artifact-availability date where verifiable (e.g.
  Wav2Vec2-Large-XLSR-53 Kazakh's `createdAt` reads 2022-03, implausibly late
  for a 2021 XLSR Fine-Tuning Week model — recorded as year-only "2021"
  rather than a specific, unverifiable month).
- **Split vs. merged variants.** Darmm Text Generation v1 (mT5) and v2
  (Qwen2.5-Coder) are kept as two entries because they use genuinely
  different base architectures. HPLT's Kazakh-English MT and HPLT+OPUS
  Kazakh-English MT are kept separate because they use different training
  data recipes on the same architecture. Qolda-AVL's 5B/9B/34B checkpoints
  are one entry (same architecture and training recipe at different scales).
- **KSC2 dual role.** The KSC2 speech corpus (in the sister
  `awesome-kaz-datasets` repository) and the KSC2 best-performing ASR
  checkpoint (in this repository) are correctly two different catalog
  entries in two different repositories — a dataset and a trained model built
  from it are different artifacts.

### Infrastructure

- Added `data/models.yaml` as the canonical, machine-readable model registry —
  the README tables, badges, dashboard, and charts are generated from it.
- Added `scripts/validate_catalog.py`, `scripts/generate_readme.py`,
  `scripts/generate_visualizations.py`, `scripts/check_links.py` — mirroring
  the architecture and visual system of the sister `awesome-kaz-datasets`
  repository.
- Added `CONTRIBUTING.md`, this `CHANGELOG.md`, and
  `.github/ISSUE_TEMPLATE/model-submission.yml`.
- Added `.github/workflows/validate.yml` — CI validates the catalog and
  checks that committed `README.md`/`assets/*.svg` match what the generators
  produce from `data/models.yaml`.

### Notes on this pass

Model discovery for this release started from a single large research pass
rather than an exhaustive, independently repeated sweep of every possible
source (Hugging Face search, GitHub, institutional pages, and Turkic-NLP
literature). Coverage is strong for ISSAI/IS2AI's published model inventory,
the SozKZ/EkiTil/TilQazyna family of independent researcher projects, and
well-known community fine-tunes (Whisper, wav2vec2, RoBERTa/BERT variants).
Explicitly flagged as incomplete for a future pass: Helsinki-NLP/OPUS Kazakh
MT model canonicalization, `facebook/mms-tts-kaz`'s current release metadata,
and a properly scoped verification of the `nur-dev/ait-*` model family
discovered incidentally during this release's research.
