"""Check saved predictions and model files using Python 3.9+."""
import csv
import json
import math
from collections import Counter
from pathlib import Path
from zipfile import ZipFile

base = Path(__file__).resolve().parent
with (base / "predictions.csv").open(newline="") as f:
    rows = list(csv.DictReader(f))
classes = ["Cats", "Dogs", "Cups", "Buildings"]
assert len({r["image_id"] for r in rows}) == 40
assert Counter(r["actual"] for r in rows) == {c: 10 for c in classes}
for i, expected in enumerate([36, 37, 37, 19], 1):
    run = f"run{i:02}"
    with ZipFile(base / (run + ".zip")) as z:
        assert z.testzip() is None
        labels = json.loads(z.read("metadata.json"))["labels"]
        assert [x.replace("Bildings", "Buildings") for x in labels] == classes
        for group in json.loads(z.read("model.json"))["weightsManifest"]:
            weights = group["weights"]
            assert all(w["dtype"] == "float32" and "quantization" not in w for w in weights)
            assert sum(len(z.read(p)) for p in group["paths"]) == sum(
                4 * math.prod(w["shape"]) for w in weights
            )
    correct = Counter()
    for row in rows:
        label = row[run + "_label"]
        assert label in classes and 0 <= float(row[run + "_score"]) <= 1
        if label == row["actual"]:
            correct[label] += 1
    total = sum(correct.values())
    assert total == expected
    print(run, f"{total}/40 ({total/40:.1%})", dict(correct))
