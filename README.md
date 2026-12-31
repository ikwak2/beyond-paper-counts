# Beyond Paper Counts

**Measuring Representation, Entry, and Persistence at ICML and NeurIPS, 2018–2024**

Jungchan Ryu and Il-Youp Kwak · Chung-Ang University

This repository accompanies a study of 26,872 accepted papers at ICML and NeurIPS. It contains the country comparisons, inputs to the entrant models, supplementary tables and code for the analyses.

## Find a result

| Question | Main article | Data |
| --- | --- | --- |
| How did country representation change relative to AI output? | Table 1 and Figs. 2–3 | [Group shares](analysis/results/figure_data/figure_2_panelB_four_group_data.csv) · [Annual data for 210 countries](data/country_comparison/country_all_timeseries.csv) |
| How similar were entrants’ prior titles to their entry papers? | Table 2 and Fig. 4 | [Annual summaries](analysis/results/tables/table_3_annual_distance.csv) · [Title coverage](analysis/results/additional_files/table_s7_distance_coverage_by_dimension.csv) |
| How was recent coauthor history associated with reappearance? | Table 3 and Fig. 5 | [Observed outcomes](data/author_checks/rq3_observed_outcomes_by_coauthor_history.csv) · [Adjusted contrasts](analysis/data/distance/rq3_exact_plus2_contrasts.csv) |

See the [table and figure index](TABLES.md) for all article and supplementary displays. The [country dictionary](data/country_comparison/DATA_DICTIONARY.md) and [model input dictionary](analysis/docs/DATA_DICTIONARY.md) describe the variables. The [methods note](docs/missing-country-bounds.md) derives the sensitivity thresholds.

## Check the files

Download the repository or clone it, open the project folder in VS Code and run this command in the terminal with Python 3.11 or later.

```bash
python verify.py
```

The check reads local files only. It verifies file integrity, sample sizes, the country comparisons and the model contrasts. [Reproduction instructions](REPRODUCTION.md) cover aggregate calculations, figures and optional model refits.

## Scope of the data

The 12,094 entrant rows have no names, DBLP identifiers, paper links or titles. We retain row order for seeded bootstrapping. Removing identifiers cannot guarantee anonymity. We do not distribute linked person, paper and affiliation records. The [source notes](analysis/docs/REPRODUCIBILITY.md) describe DBLP, OpenAlex and the external AI output data.

The supplied data support model fitting with existing distance measurements. Reconstructing the full authorship graph, computing the title embeddings again and rebuilding the 32 work-level specifications require upstream inputs outside this repository. The 12 aggregate comparisons can be recomputed from the included country counts.

## File organization

- [analysis](analysis/) contains data, protocols, estimation programs and results. Some filenames retain the numbering used when the analysis was first run.
- [data](data/) contains country series, group summaries and aggregate checks.
- [figures](figures/) contains the figure files and source graphics used in rendering.
- [scripts](scripts/) contains the summary and plotting programs. [provenance_source](provenance_source/) documents how conference records entered the study.
- [MANIFEST.csv](MANIFEST.csv) lists file sizes and SHA-256 sums. [SHA256SUMS.txt](SHA256SUMS.txt) also covers the manifest.

See the [analysis software license](analysis/LICENSE). Source datasets and external software retain their respective terms.
