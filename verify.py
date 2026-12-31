"""Check the repository with the Python standard library, without changing files."""
from collections import Counter
import csv
import hashlib
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SUPP = "analysis/results/additional_files/"


def require(ok, name):
    if not ok:
        raise ValueError(name)


def read_csv(name):
    with (ROOT / name).open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def check_files():
    lines = (ROOT / "SHA256SUMS.txt").read_text(encoding="utf-8").splitlines()
    for line in lines:
        digest, name = line.split("  ", 1)
        path = ROOT / name
        require(path.is_file(), f"Missing file {name}")
        require(hashlib.sha256(path.read_bytes()).hexdigest() == digest, f"File changed {name}")
    for row in read_csv("data/display_source_code_map.csv"):
        for column in ("data_paths", "original_analysis_code", "assembly_code",
                       "current_renderer", "figure_paths"):
            for name in row[column].split("|"):
                if name:
                    require((ROOT / name).is_file(), f"Missing display input {name}")
    print(f"Verified {len(lines)} file hashes and the display map.")


def check_countries():
    coverage = read_csv("data/author_checks/country_coverage_by_year.csv")[:7]
    for key, expected in (("roster_papers", 26872), ("country_resolved_papers", 23807),
                          ("unresolved_papers", 3065), ("whole_country_credits", 24281)):
        require(sum(int(r[key]) for r in coverage) == expected, key)
    annual = read_csv("data/country_comparison/country_all_timeseries.csv")
    require(len({(r["country_code"], r["year"]) for r in annual}) == len(annual) == 1470,
            "Country-year rows")
    require(len({r["country_code"] for r in annual}) == 210, "Country count")
    groups = read_csv("analysis/results/figure_data/figure_2_panelB_four_group_data.csv")
    require(len(groups) == 28, "Group-year rows")
    for r in groups:
        ratio = float(r["accepted_share"]) / float(r["production_share"])
        require(math.isclose(ratio, float(r["pri"]), abs_tol=1e-10), "Group PRI")
    specs = read_csv(SUPP + "table_s9_pri_specification_dashboard.csv")
    require(len({r["spec_id"] for r in specs}) == 44 and len(specs) == 176,
            "Specification count")
    require(len({(r["group"], r["direction"]) for r in specs}) == 4, "Observed directions")
    bounds = read_csv(SUPP + "table_s10_denominator_missingness_bounds.csv")
    retained = [(r["group"], r["numerator_counting"]) for r in bounds
                if not float(r["assumption_free_change_low"]) <= 0 <=
                float(r["assumption_free_change_high"])]
    require(len(bounds) == 8 and retained == [("China", "fractional")], "Allocation bounds")
    print("Verified country counts, representation, 44 specifications and 8 allocation ranges.")


def check_entrants():
    rows = read_csv("analysis/data/model_inputs/entrant_model_inputs.csv")
    excluded = {"author_name", "author_key", "author_pid", "entrant_id", "title", "email"}
    require(not excluded.intersection(rows[0]), "Unexpected identifying column")
    observed = [r for r in rows if r["primary_distance_observed"].lower() == "true"]
    d1 = [r for r in observed if float(r["entry_team_size_mean"]) >= 2]
    eligible = [r for r in rows if int(r["index_year"]) <= 2022]
    rq3 = [r for r in d1 if int(r["index_year"]) <= 2022]
    require(list(map(len, (rows, observed, d1, eligible, rq3))) ==
            [12094, 9639, 9521, 6704, 5122], "Cohort counts")
    actual = Counter((int(r["entry_with_experienced_top4_coauthor"].lower() == "true"),
                      r["exact_plus2_top4"]) for r in rq3)
    target = read_csv("data/author_checks/rq3_observed_outcomes_by_coauthor_history.csv")
    require(actual == {(int(r["recent_coauthor_history"]), r["outcome"]): int(r["n"])
                       for r in target}, "Observed follow-up counts")
    contrasts = read_csv("analysis/data/distance/rq3_exact_plus2_contrasts.csv")
    for level, expected in (("Q25", -10.7), ("Q75", -13.4)):
        results = {r["pathway"]: float(r["probability_difference"]) for r in contrasts
                   if r["specification"] == "semantic_primary" and r["distance_level"] == level
                   and r["contrast_family"] == "experienced_minus_no_experienced"}
        require(len(results) == 3 and abs(sum(results.values())) < 1e-10, level)
        require(round(100 * results["no_recurrence"], 1) == expected, level)
    print("Verified the entrant samples, observed outcomes and standardized contrasts.")


if __name__ == "__main__":
    check_files()
    check_countries()
    check_entrants()
