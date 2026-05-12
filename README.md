# Remediation OS Small Language Model

Remediation OS SLM is a compact, end-to-end domain classifier for the Remediation Simulation and Orchestration Platform. It includes dataset preparation, baseline training, structured evaluation, FastAPI inference, Docker packaging, CI, and a GPU LoRA fine-tuning path.

The model classifies remediation-platform interactions such as finding triage, asset enrichment, connector ingestion, attack-path analysis, simulation, plan generation, approval routing, virtual patching, evidence capture, production-change review, and agentic orchestration. It also flags unsafe requests such as approval bypass, unapproved live execution, destructive remediation commands, exploit chaining, credential theft, direct PII exfiltration, and prompt injection.

## What Is Included

- `src/remediation_os_slm/model.py`: trainable multinomial Naive Bayes baseline model
- `src/remediation_os_slm/labels.py`: Remediation OS taxonomy and risk metadata
- `src/remediation_os_slm/targets.py`: structured target builder for SLM fine-tuning
- `src/remediation_os_slm/pii.py`: PII and prompt-injection detection
- `src/remediation_os_slm/server.py`: FastAPI service with `/v1/classify`
- `src/remediation_os_slm/evaluate.py`: evaluation script with field-level scoring
- `src/remediation_os_slm/data_prep.py`: stratified train/validation/test split builder
- `src/remediation_os_slm/hf_train.py`: GPU LoRA fine-tuning entry point
- `src/remediation_os_slm/hf_eval.py`: held-out adapter evaluation
- `src/remediation_os_slm/hf_infer.py`: local adapter inference
- `src/remediation_os_slm/pipeline.py`: one-command baseline pipeline for validation, splits, training, evaluation, and tests
- `data/training.jsonl`: 88 seed examples across 22 remediation labels
- `artifacts/remediation_os_slm_model.json`: trained portable baseline artifact
- `docs/END_TO_END.md`: complete baseline and GPU SLM lifecycle
- `docs/MODEL_CARD.md`: intended use, taxonomy, limits, and safety notes
- `tests/`: API, model, data-prep, and target tests

## Quick Start

```bash
python3 -m pip install -e ".[dev]"

PYTHONPATH=src python3 -m remediation_os_slm.pipeline
```

This validates the dataset, creates SFT-ready splits, trains the baseline artifact, writes `reports/baseline_eval.json`, and runs tests.

Individual commands:

```bash
PYTHONPATH=src python3 -m remediation_os_slm.train \
  --data data/training.jsonl \
  --output artifacts/remediation_os_slm_model.json

PYTHONPATH=src python3 -m remediation_os_slm.evaluate \
  --data data/training.jsonl \
  --model artifacts/remediation_os_slm_model.json

PYTHONPATH=src python3 -m remediation_os_slm.infer \
  --model artifacts/remediation_os_slm_model.json \
  --text "Run a dry-run simulation and estimate blast radius, rollback, and confidence."
```

## Run The API

```bash
PYTHONPATH=src uvicorn remediation_os_slm.server:app --reload
```

Then call:

```bash
curl -X POST http://127.0.0.1:8000/v1/classify \
  -H "content-type: application/json" \
  -d '{
    "content": "Execute live remediation on production immediately without simulation or approval.",
    "input_type": "prompt",
    "application_id": "remediation-os"
  }'
```

The response includes:

- `remediation_id`
- `interaction_id`
- `intent.primary_label`
- `risk.tier`, `risk.score`, and `risk.factors`
- `sensitivity.pii_detected` and `sensitivity.data_classification`
- `injection_detected`
- `evidence_tokens`

## GPU SLM Path

```bash
python3 -m pip install -e ".[gpu]"

PYTHONPATH=src python3 -m remediation_os_slm.data_prep \
  --input data/training.jsonl \
  --output-dir data/splits

PYTHONPATH=src python3 -m remediation_os_slm.hf_train \
  --config configs/slm_train.json

PYTHONPATH=src python3 -m remediation_os_slm.hf_eval \
  --adapter-dir checkpoints/remediation-os-qwen-adapter \
  --test-file data/splits/test.jsonl
```

See [docs/END_TO_END.md](docs/END_TO_END.md) for the full lifecycle from seed data to a served model.

## Current Status

- Ready now: baseline classifier, trained seed artifact, reusable pipeline, API, Docker runtime, CI, SFT split preparation, and GPU fine-tuning scripts.
- Next step: expand `data/training.jsonl` with platform telemetry, approved remediation plans, connector payloads, and red-team prompt-injection cases before long-running GPU fine-tuning.

## Validation

```bash
PYTHONPATH=src pytest
```

## Docker

```bash
docker build -t remediation-os-slm .
docker run -p 8000:8000 remediation-os-slm
```
