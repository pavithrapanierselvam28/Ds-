
def prepare_company(company):
    profile = company.get("profile") or {}
    relationships = company.get("relationships") or {}
    financials = company.get("financials") or {}
    litigation = company.get("litigation") or {}

    directors = relationships.get("directors") or []
    shareholders = relationships.get("shareholders") or []
    financial_years = financials.get("years") or []
    cases = litigation.get("cases") or []

    director_details = [
        {
            "name": director.get("name"),
            "designation": director.get("designation"),
            "appointedOn": director.get("appointedOn"),
        }
        for director in directors
    ]

    shareholder_details = [
        {
            "type": shareholder.get("type"),
            "name": shareholder.get("name"),
            "percentage": shareholder.get("percentage"),
        }
        for shareholder in shareholders
    ]

    financial_details = []

    for year in sorted(
        financial_years,
        key=lambda item: item.get("financialYear") or 0
    ):
        statements = year.get("statements") or {}
        ratios = year.get("ratiosAndMetrics") or {}

        financial_details.append({
            "financialYear": year.get("financialYear"),
            "financialYearEnd": year.get("financialYearEnd"),
            "audit": year.get("audit") or {},
            "statements": {
                key: statements.get(key)
                for key in [
                    "revenue", "grossProfit", "operatingProfit",
                    "profitBeforeTax", "profitAfterTax", "cash",
                    "totalAssets", "totalLiabilities", "totalEquity",
                    "borrowings", "currentAssets", "currentLiabilities",
                    "operatingCashFlow", "capitalExpenditure",
                ]
            },
            "ratiosAndMetrics": ratios,
        })

    litigation_details = cases

    return {
        "registrationNumber": company.get("registrationNumber"),
        "profile": {
            "companyName": profile.get("companyName"),
            "status": profile.get("status"),
            "companyType": profile.get("companyType"),
            "incorporationDate": profile.get("incorporationDate"),
            "industry": profile.get("industry"),
            "state": profile.get("state"),
            "natureOfBusiness": profile.get("natureOfBusiness"),
            "shareCapital": profile.get("shareCapital"),
            "formerNames": profile.get("formerNames"),
        },
        "directors": director_details,
        "shareholders": shareholder_details,
        "financialYears": financial_details,
        "litigationCases": litigation_details,
    }
