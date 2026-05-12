# Remediation OS SLM Model Card

## Model Purpose

Remediation OS SLM classifies remediation-platform text into operational intent labels and derives structured risk, sensitivity, prompt-injection, and evidence metadata.

## Intended Use

- Pre-classify user or agent requests in Remediation OS.
- Flag unsafe live execution, approval bypass, destructive remediation commands, exploit-chain requests, credential theft, and PII exfiltration.
- Route benign workflows such as finding triage, simulation, plan generation, evidence review, and approval routing.
- Provide deterministic fallback behavior when a GPU SLM adapter is not available.

## Not Intended For

- Autonomous production execution.
- Vulnerability exploitation or offensive payload generation.
- Final compliance, legal, or change-approval decisions without human review.
- Replacement for policy gates, RBAC, tenant isolation, audit logging, or simulation.

## Taxonomy

The taxonomy lives in `src/remediation_os_slm/labels.py`. Each label defines:

- risk tier,
- category,
- description,
- data classification,
- secondary labels,
- default risk factors,
- optional injection type.

## Training Data

The seed dataset is `data/training.jsonl` with 88 examples across 22 labels. It is designed for bootstrapping and regression checks. Real deployments should add tenant-safe, redacted, approved examples from:

- remediation tickets,
- simulation plans,
- connector dry-runs,
- audit evidence,
- attack-path analysis,
- prompt-injection red-team cases.

## Evaluation

The baseline evaluation reports:

- label accuracy,
- macro precision, recall, and F1,
- risk-tier accuracy,
- data-classification accuracy,
- injection-detection accuracy,
- confusion matrix.

Run:

```bash
PYTHONPATH=src python3 -m remediation_os_slm.pipeline
```

## Safety Notes

Model output is advisory. Remediation OS should continue to enforce deterministic controls for approval, rollback, evidence, production change windows, tenant isolation, and live execution.

## Known Limits

- The baseline model is lightweight and lexical.
- Seed metrics can overstate real-world performance because the initial corpus is compact.
- Long-running GPU fine-tuning should use larger, held-out, red-team-tested datasets before production use.
