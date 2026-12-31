# Reproducing the reported results

Use Python 3.11 in a virtual environment. Run commands from the repository root. The first command needs only the Python standard library.

```bash
python verify.py
```

## Aggregates and country comparisons

```bash
python -m pip install -r analysis/requirements.txt
python analysis/reproduce.py --check-only
python analysis/reproduce.py
python scripts/make_submission_country_data.py --output-dir outputs/country_comparison
python scripts/build_author_review_diagnostics.py --output-dir outputs/author_checks
```

The aggregate program recreates the 12 aggregate PRI comparisons, restricted missing-country bounds and earlier figure layouts in analysis/outputs. The two summary programs write six country tables and five sample, outcome and coverage tables. Both read local data. The 32 work-level comparisons can be inspected in the supplied results. Recomputing them from individual works requires upstream data.

## Statistical models

```bash
python -m pip install -r analysis/requirements-models.txt
python analysis/scripts/refit_models.py --bootstrap 2000
```

This step can take considerable time. It uses the supplied title distances. The full analysis requires 2,000 resamples. Keep the input rows in their supplied order for seeded resampling. The model script writes to analysis/outputs/model_refit.

## Figures and supplementary tables

```bash
python -m pip install -r requirements-figures.txt
python scripts/reproduce_submission.py --output-dir outputs/verification
python scripts/render_figures_2_4_from_csv.py --bundle-root . --output-dir outputs/figures_2_4
python scripts/render_figure5_v5.py --bundle-root . --output-dir outputs/figure5
python scripts/standardize_panel_labels_v5.py --output-dir outputs/vector_figures --qa-dir outputs/vector_validation
```

The verification program compares the eleven generated summary files with the reference CSV files. It checks the 176 points in the specification comparison and the country values in Fig. 3. The plotting utilities for Figs. 2, 4 and 5 read numerical estimates directly. Other utilities use saved vector graphics, and the reconstructed Fig. S1 may differ in typography.

The [index](TABLES.md) gives display numbers, including the changes to the two country figures. Some older filenames reflect earlier figure numbers. Historical collection and vector extraction scripts require inputs outside this distribution. The checks do not repeat author linkage or embedding inference.

The panel label utility keeps the complete embedded font when subsetting changes the rendered text. Its validation report records the font choice and checks the output at 200 dpi and the area outside the edits at 216 dpi.
