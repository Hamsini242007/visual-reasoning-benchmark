import json
from pathlib import Path
from collections import defaultdict

ROOT = Path(__file__).resolve().parents[2]

RESULTS = ROOT / "data/results/evaluation_results.json"
OUTPUT = ROOT / "data/results/reliability_report.json"

data = json.loads(RESULTS.read_text(encoding="utf-8"))

stats = defaultdict(lambda: {
    "total": 0,
    "responses": 0,
    "empty": 0,
    "correct": 0,
})

for item in data:
    model = item["model"]
    stats[model]["total"] += 1

    if item["prediction"].strip():
        stats[model]["responses"] += 1
    else:
        stats[model]["empty"] += 1

    stats[model]["correct"] += int(item["correct"])

report = {}

for model, values in stats.items():
    total = values["total"]
    responses = values["responses"]

    report[model] = {
        **values,
        "response_rate_percent": round(responses / total * 100, 2),
        "accuracy_on_responses_percent": round(
            values["correct"] / responses * 100, 2
        ) if responses else 0,
        "end_to_end_success_percent": round(
            values["correct"] / total * 100, 2
        ),
    }

OUTPUT.parent.mkdir(parents=True, exist_ok=True)
OUTPUT.write_text(json.dumps(report, indent=2), encoding="utf-8")

print(json.dumps(report, indent=2))
print(f"\nSaved report: {OUTPUT}")