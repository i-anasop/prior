"""Integrity checks for the trained model, the dataset and the built site."""
import csv
import json
import math
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
MODEL = json.loads((ROOT / "model" / "prior_model.json").read_text(encoding="utf-8"))


def test_priors_sum_to_one():
    assert math.isclose(sum(MODEL["priors"]), 1.0, abs_tol=1e-9)
    assert len(MODEL["priors"]) == len(MODEL["classes"]) == 3


def test_feature_likelihoods_are_distributions():
    for feature in MODEL["features"]:
        for k in range(3):
            total = sum(row[k] for row in feature["likelihood"].values())
            assert math.isclose(total, 1.0, abs_tol=1e-9), feature["name"]


def test_group_tables_are_distributions():
    names = {f["name"] for f in MODEL["features"]}
    for group in MODEL["groups"]:
        assert set(group["members"]) <= names
        for k in range(3):
            total = sum(row[k] for row in group["table"].values())
            assert math.isclose(total, 1.0, abs_tol=1e-9), group["name"]


def test_metrics_are_plausible():
    extras = MODEL["extras"]
    assert 0.6 < MODEL["metrics"]["Accuracy"] < 0.9
    assert 0.5 < extras["binary"]["auc"] <= 1.0
    assert sum(sum(r) for r in extras["confusion"]) == extras["counts"]["test"]


def test_dataset_has_expected_size():
    with open(ROOT / "data" / "dataset.csv", encoding="utf-8-sig", newline="") as fh:
        rows = list(csv.reader(fh))
    assert len(rows) - 1 == MODEL["extras"]["counts"]["students"] == 4424


def test_app_embeds_the_current_model():
    app = (ROOT / "web" / "app" / "index.html").read_text(encoding="utf-8")
    assert json.dumps(MODEL, separators=(",", ":")) in app
