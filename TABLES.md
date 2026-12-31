# Table and figure index

The numbers on the left match the article and its single supplementary PDF. Follow the links to find the corresponding data, even when the filename uses an earlier number. The [complete file map](data/display_source_code_map.csv) also identifies analysis and rendering scripts.

## Article

| Display | Description | Data |
| --- | --- | --- |
| Table 1 | Country credits, shares and PRI | [Four groups](analysis/results/figure_data/figure_2_panelB_four_group_data.csv), rows for 2018 and 2024 |
| Table 2 | Distance availability and yearly estimates | [Observed and standardized estimates](analysis/results/tables/table_3_annual_distance.csv) · [Coverage by entry year](analysis/results/additional_files/table_s7_distance_coverage_by_dimension.csv) |
| Table 3 | Unadjusted follow-up and entry teams | [Counts](data/author_checks/rq3_observed_outcomes_by_coauthor_history.csv) · [Team size](data/author_checks/rq3_group_descriptives.csv) · [Shared range](data/author_checks/rq3_team_size_overlap.csv) |
| Fig. 1 | Eligibility and analysis samples | [Population counts](analysis/results/tables/table_1_analysis_populations.csv) · [Entrant flow](data/author_checks/cohort_sample_flow.csv) |
| Fig. 2 | Representation and sensitivity | [Pooled](analysis/results/figure_data/figure_2_panelA_aggregate_data.csv) · [Four groups](analysis/results/figure_data/figure_2_panelB_four_group_data.csv) · [Bounds](analysis/results/additional_files/table_s10_denominator_missingness_bounds.csv) |
| Fig. 3 | Countries selected by 2018 credits | [Selection rule and ranks](data/country_comparison/country_selection.csv) · [Endpoints](data/country_comparison/country_case_endpoints.csv) |
| Fig. 4 | Calibration and annual distance | [Pilot coordinates](analysis/data/figure_inputs/figure3_calibration_coordinates.csv) · [Yearly estimates](analysis/results/tables/table_3_annual_distance.csv) |
| Fig. 5 | Exact two-cycle reappearance | [Probabilities](analysis/data/distance/rq3_exact_plus2_probabilities.csv) · [Contrasts](analysis/data/distance/rq3_exact_plus2_contrasts.csv) |

## Online Resource 1

| Display | Description | Data |
| --- | --- | --- |
| Table S1 | Country coverage | [Annual](data/author_checks/country_coverage_by_year.csv) · [By venue and year](data/provenance/country_roster_coverage_by_venue_year.csv) |
| Table S2 | Output denominator sensitivity | [Unrestricted](analysis/results/additional_files/table_s10_denominator_missingness_bounds.csv) · [Restricted](analysis/results/additional_files/table_s10b_restricted_missingness_bounds.csv) |
| Table S3 | Pilot calibration | [Six criteria](analysis/results/additional_files/table_s2_distance_calibration_gates.csv) |
| Table S4 | Standardized contrasts | [Entry coauthor history](analysis/data/distance/rq2_experienced_coauthor_contrasts.csv) · [Follow-up pathways and interactions](analysis/data/distance/rq3_exact_plus2_contrasts.csv) |
| Fig. S1 | 44 observed-data specifications | [176 group-by-specification results](analysis/results/additional_files/table_s9_pri_specification_dashboard.csv) |
| Fig. S2 | Fractional-count bounds | [Denominator allocations](analysis/results/additional_files/table_s10_denominator_missingness_bounds.csv) |
| Fig. S3 | External AI output comparison | [Annual shares](analysis/results/additional_files/table_s12_external_production_trajectories.csv) · [Endpoints](analysis/results/additional_files/table_s13_external_production_endpoints.csv) |
| Fig. S4 | Eleven countries over seven years | [Country trajectories](data/country_comparison/country_case_timeseries.csv) |
| Fig. S5 | Randomization margins | [Pilot coordinates](analysis/data/figure_inputs/figure3_calibration_coordinates.csv) |
| Fig. S6 | Distance by country group | [Annual summaries](analysis/results/additional_files/table_s14_country_group_distance_by_year.csv) · [Pooled summaries](analysis/results/additional_files/table_s15_country_group_distance_pooled.csv) |
| Fig. S7 | Distance and coauthor history | [Alternative specifications](analysis/results/additional_files/table_s4_diagnostic_d1_sensitivity.csv) |
| Fig. S8 | Reappearance in either of two cycles | [Probabilities](analysis/results/additional_files/table_s16_within_two_probabilities.csv) · [Contrasts](analysis/results/additional_files/table_s17_within_two_contrasts.csv) |

## Other supplementary tables

- [Missing country information on accepted papers](analysis/results/additional_files/table_s11_numerator_missingness_boundary.csv) uses the primary output shares. Table S2 uses a separate first-position output denominator.
- [Country endpoints for all 210 countries](data/country_comparison/country_all_endpoints.csv) and [annual credit totals](data/country_comparison/country_annual_totals.csv) use the primary specification.
- [Distance availability](analysis/results/additional_files/table_s3_distance_observation_missingness.csv), [follow-up sensitivity analyses](analysis/results/additional_files/table_s5_rq3_all_contrasts_and_sensitivities.csv) and [model diagnostics](analysis/results/additional_files/table_s8_rq3_model_diagnostics.csv) give the additional checks.

The file stem rq1_year refers to the article's RQ2. The stem rq2_experienced refers to diagnostic D1. Files beginning with rq3_exact_plus2 correspond to RQ3. The figure files for current supplementary Figs. S3 and S4 retain the earlier numbers S4 and S9, respectively.
