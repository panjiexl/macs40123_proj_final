# MACS-40123 — Proposal/Feasibility Package
# MACS-40123 — Iteration 1: Proposal / Feasibility

**Student:** Yue Xu 
**Repo:** Proposal/feasibility package for Iteration 1.

## What’s included
- `notebooks/proposal.ipynb` — RQ, Data & EDA, Methods & Feasibility (executed; shows figure + R²/MAE)
- `scripts/` — `text_emoji_features.py`, `audio_image_processing.py` (audio/image stubs with final function signatures)
- `data/raw/posts.csv` — structure-equal mock data (replace with real data later)
- `reports/figures/likes_hist.png` — EDA figure
- `requirements.txt`

## Quick start
```bash
# Python 3.13+ recommended
python3 -m pip install -r requirements.txt

# Open the notebook and Run All
# (VS Code → open repo → notebooks/proposal.ipynb → Run All)

# Optional: export HTML via nbconvert
python3 -m pip install --user "nbconvert>=7" jinja2 tinycss2 pygments beautifulsoup4 mistune nbformat nbclient
jupyter nbconvert --to html notebooks/proposal.ipynb --output ../reports/proposal_executed.html
