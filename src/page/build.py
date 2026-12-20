"""Build docs/index.html from src/page/template.html and outputs/results.json."""
import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def clean(x):
    if isinstance(x, float) and math.isnan(x):
        return None
    if isinstance(x, dict):
        return {k: clean(v) for k, v in x.items()}
    if isinstance(x, list):
        return [clean(v) for v in x]
    return x


def main():
    raw = (ROOT / "outputs/results.json").read_text().replace("NaN", "null")
    res = clean(json.loads(raw))
    html = (ROOT / "src/page/template.html").read_text()
    html = (html.replace("__RESULTS__", json.dumps(res, separators=(",", ":")))
                .replace("__N_EVENTS__", str(res["n_events"]))
                .replace("__D30__", str(res["d30_retention_buyers_pct"])))
    (ROOT / "docs/index.html").write_text(html)
    print("wrote docs/index.html", len(html))


if __name__ == "__main__":
    main()
