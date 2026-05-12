from remediation_os_slm.labels import TAXONOMY
from remediation_os_slm.pipeline import validate_dataset
from remediation_os_slm.train import load_jsonl


def test_training_dataset_uses_known_taxonomy_labels() -> None:
    rows = load_jsonl("data/training.jsonl")
    report = validate_dataset(rows)
    assert report["valid"] is True
    assert report["label_count"] == len(TAXONOMY)


def test_dataset_validation_rejects_unknown_label() -> None:
    report = validate_dataset([{"text": "example", "label": "UNKNOWN"}])
    assert report["valid"] is False
    assert report["unknown_labels"] == ["UNKNOWN"]
