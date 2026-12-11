"""Reproducible summary printer for the 2026 Zero-PII Missed-Call Benchmark."""

import csv
import json
import pathlib

BASE = pathlib.Path(__file__).resolve().parent


def main() -> None:
    summary = json.loads((BASE / "mao_ai_2026_missed_calls_study_summary.json").read_text(encoding="utf-8"))
    st = summary["study"]
    print(
        f"Audited SMBs: {st['audited_businesses_n']:,} | Countries: {st['countries_n']} | "
        f"Cities: {st['cities_n']} | Cohorts (n>=15): {st['indexable_city_cohorts_n']}"
    )
    print(
        f"Median closed hours/week: {st['median_closed_hours_wk']}/{st['hours_in_week']} "
        f"({st['median_unattended_pct']}%) | Weekend closed: {st['weekend_closed_pct']}%"
    )
    with (BASE / "mao_ai_2026_missed_calls_by_country.csv").open(encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    print("Top 5 countries by weekend closure:")
    for r in rows[:5]:
        print(f"  {r['country_code']} ({r['country_en']}): n={r['n_businesses']}, weekend={r['weekend_closed_pct']}%")


if __name__ == "__main__":
    main()
