# Final submission checklist

- [ ] Download the official UCI archive and place the original `hour.csv` in `data/`.
- [ ] Run `pip install -r requirements.txt`.
- [ ] Run `python analysis/eda.py`; verify ten figures and `reports/eda_summary.json` are generated.
- [ ] Execute every cell in `notebooks/analysis.ipynb` and complete the conclusion using observed outputs.
- [ ] Run the dashboard locally with `python -m http.server 8000` and test all six filters, reset, upload, and all ten charts.
- [ ] Run `node tests/test_filters.js`.
- [ ] Push the complete folder to a public GitHub repository.
- [ ] Set GitHub Pages source to GitHub Actions and verify the deployment workflow succeeds.
- [ ] Open the public Pages URL in a private browser window.
- [ ] Record a 5–10 minute demo and submit the repository URL, live URL, and ZIP as required by the course portal.

**Academic note:** The dataset approval requested by the instructor in the project brief should be obtained/confirmed before final submission.
