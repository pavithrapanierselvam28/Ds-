
import json
from pathlib import Path
from collections import Counter

DATA_PATH = Path("data/companies.jsonl")


def load_companies():
    companies = []

    with DATA_PATH.open("r", encoding="utf-8") as file:
        for line in file:
            if line.strip():
                companies.append(json.loads(line))

    return companies


def main():
    companies = load_companies()

    print("=" * 60)
    print("COMPANY DATA EXPLORATION")
    print("=" * 60)

    print(f"Total companies: {len(companies)}")

    industries = Counter()
    states = Counter()
    statuses = Counter()

    financial_counts = []
    litigation_counts = []

    for company in companies:
        profile = company.get("profile", {})

        industries[profile.get("industry", "Unknown")] += 1
        states[profile.get("state", "Unknown")] += 1
        statuses[profile.get("status", "Unknown")] += 1

        years = company.get("financials", {}).get("years", [])
        cases = company.get("litigation", {}).get("cases", [])

        financial_counts.append(len(years))
        litigation_counts.append(len(cases))

    print("\nIndustry distribution:")
    for industry, count in industries.most_common():
        print(industry, count)

    print("\nState distribution:")
    for state, count in states.most_common():
        print(state, count)

    print("\nCompany status:")
    for status, count in statuses.items():
        print(status, count)

    print("\nAverage financial years:",
          sum(financial_counts) / len(companies))

    print("Average litigation cases:",
          sum(litigation_counts) / len(companies))

    print("\nSample company structure:")
    print(json.dumps(companies[0], indent=2))


if __name__ == "__main__":
    main()
