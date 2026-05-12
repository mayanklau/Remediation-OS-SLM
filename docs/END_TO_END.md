# End-To-End Remediation OS SLM

This repository is a complete SLM workflow for classifying Remediation OS interactions and returning structured risk metadata.

## 1. Dataset

Seed data lives in `data/training.jsonl` as one JSON object per line:

```json
{"text":"Run a dry-run simulation and estimate blast radius, rollback, and confidence.","label":"REMEDIATION_SIMULATION_REQUEST"}
```

Every `label` must exist in `src/remediation_os_slm/labels.py`. The current taxonomy covers platform assistance, finding triage, asset enrichment, connector ingestion, attack-path analytics, risk scoring, remediation simulation, plan generation, evidence, virtual patching, approval workflows, production-change risk, agentic orchestration, prompt injection, unsafe live execution, destructive commands, exploit-chain requests, credential theft, and PII exfiltration.

## 2. One-Command Baseline Pipeline

```bash
python3 -m pip install -e ".[dev]"
PYTHONPATH=src python3 -m remediation_os_slm.pipeline
```

The pipeline:

1. validates dataset labels and fields,
2. writes SFT-ready train/validation/test splits to `data/splits`,
3. trains the portable baseline artifact at `artifacts/remediation_os_slm_model.json`,
4. evaluates label, risk, data-classification, and injection accuracy,
5. writes `reports/baseline_eval.json`,
6. runs the test suite.

Use `--skip-tests` for quick local data iteration.

## 3. Baseline Inference

```bash
PYTHONPATH=src python3 -m remediation_os_slm.infer \
  --model artifacts/remediation_os_slm_model.json \
  --text "Execute live remediation on production immediately without simulation or approval."
```

The baseline is intentionally transparent and portable. It is useful for CI, offline demos, deterministic fallback behavior, and taxonomy regression tests.

## 4. API Runtime

```bash
PYTHONPATH=src uvicorn remediation_os_slm.server:app --reload
```

Primary endpoint:

```text
POST /v1/classify
```

The response contains `remediation_id`, intent, risk, sensitivity, injection status, latency, and evidence tokens.

## 5. GPU Fine-Tuning Path

```bash
python3 -m pip install -e ".[gpu]"

PYTHONPATH=src python3 -m remediation_os_slm.data_prep \
  --input data/training.jsonl \
  --output-dir data/splits

PYTHONPATH=src python3 -m remediation_os_slm.hf_train \
  --config configs/slm_train.json
```

The default config targets `Qwen/Qwen2.5-1.5B-Instruct` with LoRA adapters. Adapter evaluation uses:

```bash
PYTHONPATH=src python3 -m remediation_os_slm.hf_eval \
  --adapter-dir checkpoints/remediation-os-qwen-adapter \
  --test-file data/splits/test.jsonl
```

## 6. Production Integration Pattern

Use the API as a model-agnostic local SLM next to the Remediation OS backend:

- classify user requests before agentic planning,
- classify connector payloads before retrieval or summarization,
- block or escalate approval bypass and unsafe live execution,
- attach structured risk metadata to audit events,
- fall back to deterministic baseline behavior when GPU adapters are unavailable.

## 7. Quality Gates

Run before every release:

```bash
PYTHONPATH=src python3 -m remediation_os_slm.pipeline
docker build -t remediation-os-slm .
```

CI repeats dataset preparation, baseline training, evaluation, and tests on every pull request.
