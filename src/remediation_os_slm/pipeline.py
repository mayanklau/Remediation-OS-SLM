from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

from .data_prep import load_jsonl, stratified_split, write_jsonl
from .evaluate import evaluate_model
from .formatting import format_sft_example
from .labels import TAXONOMY
from .model import RemediationOSMiniModel


def validate_dataset(rows: list[dict[str, str]]) -> dict[str, object]:
    labels = sorted({row.get("label", "") for row in rows})
    unknown_labels = sorted(label for label in labels if label not in TAXONOMY)
    missing_fields = [
        index
        for index, row in enumerate(rows, start=1)
        if not isinstance(row.get("text"), str) or not isinstance(row.get("label"), str)
    ]
    return {
        "samples": len(rows),
        "labels": labels,
        "label_count": len(labels),
        "unknown_labels": unknown_labels,
        "missing_field_rows": missing_fields,
        "valid": not unknown_labels and not missing_fields,
    }


def write_report(path: Path, payload: dict[str, object]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")


def run_tests() -> int:
    return subprocess.run(
        [sys.executable, "-m", "pytest"],
        check=False,
        stdout=sys.stdout,
        stderr=sys.stderr,
    ).returncode


def main() -> None:
    parser = argparse.ArgumentParser(description="Run the end-to-end Remediation OS SLM baseline pipeline.")
    parser.add_argument("--data", default="data/training.jsonl", help="Source labeled JSONL dataset.")
    parser.add_argument("--artifact", default="artifacts/remediation_os_slm_model.json", help="Baseline model artifact path.")
    parser.add_argument("--splits-dir", default="data/splits", help="Output directory for SFT-ready splits.")
    parser.add_argument("--report", default="reports/baseline_eval.json", help="Evaluation report path.")
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--skip-tests", action="store_true", help="Skip pytest after training and evaluation.")
    args = parser.parse_args()

    rows = load_jsonl(args.data)
    dataset_report = validate_dataset(rows)
    if not dataset_report["valid"]:
        print(json.dumps({"dataset": dataset_report}, indent=2), file=sys.stderr)
        raise SystemExit(2)

    train_rows, validation_rows, test_rows = stratified_split(
        rows=rows,
        seed=args.seed,
        train_ratio=0.7,
        validation_ratio=0.15,
    )

    splits_dir = Path(args.splits_dir)
    write_jsonl(splits_dir / "train.jsonl", [format_sft_example(row["text"], row["label"]) for row in train_rows])
    write_jsonl(
        splits_dir / "validation.jsonl",
        [format_sft_example(row["text"], row["label"]) for row in validation_rows],
    )
    write_jsonl(splits_dir / "test.jsonl", [format_sft_example(row["text"], row["label"]) for row in test_rows])

    model = RemediationOSMiniModel()
    model.train(rows)
    artifact_path = Path(args.artifact)
    artifact_path.parent.mkdir(parents=True, exist_ok=True)
    model.save(artifact_path)

    evaluation = evaluate_model(rows, model)
    report = {
        "pipeline": "remediation-os-slm-baseline",
        "dataset": dataset_report,
        "splits": {
            "train": len(train_rows),
            "validation": len(validation_rows),
            "test": len(test_rows),
        },
        "artifact": str(artifact_path),
        "evaluation": evaluation,
    }
    write_report(Path(args.report), report)

    test_status = 0 if args.skip_tests else run_tests()
    report["tests"] = {"status": "skipped" if args.skip_tests else "passed" if test_status == 0 else "failed"}
    write_report(Path(args.report), report)

    print(json.dumps(report, indent=2))
    raise SystemExit(test_status)


if __name__ == "__main__":
    main()
