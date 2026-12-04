
def format_rm(value):
    if value is None:
        return "Not available"

    return f"RM {value:,.0f}"


def calculate_growth(old_value, new_value):
    if old_value is None or new_value is None:
        return None

    if old_value == 0:
        return None

    return ((new_value - old_value) / abs(old_value)) * 100


def get_financial_analysis(company):
    years = company.get("financials", {}).get("years", [])

    # Sort oldest to newest
    years = sorted(
        years,
        key=lambda x: x.get("financialYear", 0)
    )

    if not years:
        return {
            "available": False,
            "message": "No financial records available."
        }

    latest = years[-1]
    statements = latest.get("statements", {})
    audit = latest.get("audit", {})

    analysis = {
        "available": True,
        "latest_year": latest.get("financialYear"),
        "audit_opinion": audit.get("opinion"),
        "revenue": statements.get("revenue"),
        "net_profit": statements.get("profitAfterTax"),
        "operating_cash_flow": statements.get("operatingCashFlow"),
        "borrowings": statements.get("borrowings"),
        "total_equity": statements.get("totalEquity"),
        "historical_trend": []
    }

    for year in years:
        data = year.get("statements", {})

        analysis["historical_trend"].append({
            "year": year.get("financialYear"),
            "revenue": data.get("revenue"),
            "net_profit": data.get("profitAfterTax"),
            "operating_cash_flow": data.get("operatingCashFlow")
        })

    if len(years) >= 2:
        previous = years[-2]
        previous_revenue = previous.get(
            "statements", {}
        ).get("revenue")

        growth = calculate_growth(
            previous_revenue,
            statements.get("revenue")
        )

        analysis["revenue_growth_percent"] = (
            round(growth, 2) if growth is not None else None
        )

    return analysis


def prepare_company(company):
    profile = company.get("profile", {})
    relationships = company.get("relationships", {})
    litigation = company.get("litigation", {})

    directors = relationships.get("directors", [])
    shareholders = relationships.get("shareholders", [])
    cases = litigation.get("cases", [])

    return {
        "registration_number": company.get("registrationNumber"),
        "company_name": profile.get("companyName"),
        "status": profile.get("status"),
        "industry": profile.get("industry"),
        "state": profile.get("state"),
        "incorporation_date": profile.get("incorporationDate"),
        "nature_of_business": profile.get("natureOfBusiness"),
        "share_capital": profile.get("shareCapital"),
        "former_names": profile.get("formerNames", []),

        "director_count": len(directors),
        "directors": directors,

        "shareholders": shareholders,
        "financial_analysis": get_financial_analysis(company),

        "litigation_count": len(cases),
        "litigation_cases": cases
    }
