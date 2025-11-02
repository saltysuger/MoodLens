# ...existing code...
#!/usr/bin/env bash
# Quick 3-minute demo script for Emotion Companion (run from project root)
set -euo pipefail
DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$DIR"

echo "=== Demo: Emotion Companion (project root: $DIR) ==="
echo

# 1) Virtual env + deps (safe: won't fail if venv exists)
read -r -p "Create/activate virtualenv and install deps? [Y/n] " ans
ans=${ans:-Y}
if [[ "$ans" =~ ^[Yy] ]]; then
  python3 -m venv .venv || true
  # shellcheck source=/dev/null
  source .venv/bin/activate
  echo "Installing requirements (may take a moment)..."
  pip install -r requirements.txt || echo "pip install failed or skipped (you can install manually)"
fi

# Ensure data dir
mkdir -p data
echo "Data directory: $DIR/data"

# 2) Optionally run interactive main.py (for live demo)
read -r -p "Run interactive CLI now? (You can demo adding an entry) [y/N] " run_cli
if [[ "$run_cli" =~ ^[Yy] ]]; then
  echo "Launching interactive CLI. After demo, exit to continue the script."
  python3 main.py
fi

# 3) Non-interactive demo: write sample entries to data/moods.json
read -r -p "Write sample entries to data/moods.json for automated demo? [Y/n] " write_sample
write_sample=${write_sample:-Y}
if [[ "$write_sample" =~ ^[Yy] ]]; then
  cat > data/moods.json <<'JSON'
[
  {"timestamp":"2025-10-29T09:00:00","emotion":"grateful","note":"Had a good morning walk","location":"home"},
  {"timestamp":"2025-10-30T20:30:00","emotion":"tired","note":"Long day at work","location":"work"},
  {"timestamp":"2025-10-31T11:00:00","emotion":"happy","note":"Coffee with a friend","location":"cafe"}
]
JSON
  echo "Wrote 3 sample entries to data/moods.json"
fi

# 4) Run analyzer + predictor (print outputs)
echo
echo "=== Analyzer & Predictor output ==="
python3 - <<'PY'
from storage_manager import StorageManager
from analyzer import Analyzer
from predictor import predict_trends
sm = StorageManager()
entries = sm.load_entries()
print("Loaded entries:", len(entries))
an = Analyzer(entries)
print("\n-- Text Report --")
print(an.generate_report(days=7))
print("\n-- Trend Prediction --")
print(predict_trends(entries, days=7))
PY

# 5) Attempt to generate visualization (if matplotlib available)
read -r -p "Attempt to generate PNG visualization (requires matplotlib)? [Y/n] " gen_vis
gen_vis=${gen_vis:-Y}
if [[ "$gen_vis" =~ ^[Yy] ]]; then
  python3 - <<'PY' || true
try:
    from storage_manager import StorageManager
    from viz import generate_visual_report
    sm = StorageManager()
    entries = sm.load_entries()
    out = generate_visual_report(entries, days=7)
    print("Saved visualization:", out)
    import os
    try:
        os.system(f'open "{out}"')
    except Exception:
        pass
except Exception as e:
    print("Visualization failed (matplotlib may be missing):", e)
PY
fi

echo
echo "Demo complete. Suggested live steps if you skipped interactive run:"
echo "  1) python3 main.py    # run interactive CLI"
echo "  2) cat data/moods.json | python3 -m json.tool   # inspect saved entries"
# ...existing code...