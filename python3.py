
import json
import time
from pathlib import Path

from openai import OpenAI


# Groq API configuration
client = OpenAI(
    api_key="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",
    base_url="https://api.groq.com/openai/v1"
)

MODEL = "openai/gpt-oss-120b"

DATA_PATH = Path("data/companies.jsonl")
OUTPUT_PATH = Path("summaries/v1.jsonl")


def load_companies():
    companies = []

    with DATA_PATH.open("r", encoding="utf-8") as file:
        for line in file:
            if line.strip():
                companies.append(json.loads(line))

    return companies


def generate_summary(company):

    prompt = f"""
You are a business analyst evaluating companies
for potential suppliers and project partners.

Analyse the following company record:

{json.dumps(company, ensure_ascii=False)}

Write a professional company summary of 120-180 words.

Cover:
1. Company name, industry and location.
2. Business activities and background.
3. Directors and shareholder structure.
4. Financial performance and trends.
5. Significant litigation cases.
6. Potential strengths and risks.

IMPORTANT:
- Only use information provided.
- Do not invent missing information.
- Mention financial figures in RM.
- Identify plaintiff or defendant in litigation.
- Highlight positive and negative financial trends.
- Do not make unsupported recommendations.
- Use professional and concise language.

Return only the summary.
"""

    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {
                "role": "system",
                "content": "You are an experienced business analyst."
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.2,
        max_tokens=350
    )

    return response.choices[0].message.content.strip()


def main():

    companies = load_companies()

    OUTPUT_PATH.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    completed = set()

    if OUTPUT_PATH.exists():
        with OUTPUT_PATH.open("r", encoding="utf-8") as file:
            for line in file:
                if line.strip():
                    record = json.loads(line)
                    completed.add(record["registrationNumber"])

    print(f"Total companies: {len(companies)}")
    print(f"Already completed: {len(completed)}")

    for index, company in enumerate(companies, start=1):

        registration_number = company.get("registrationNumber")

        if registration_number in completed:
            print(f"[{index}/{len(companies)}] Skipping {registration_number}")
            continue

        print(f"[{index}/{len(companies)}] Processing {registration_number}")

        try:
            summary = generate_summary(company)

            result = {
                "registrationNumber": registration_number,
                "summary": summary
            }

            with OUTPUT_PATH.open("a", encoding="utf-8") as file:
                file.write(
                    json.dumps(result, ensure_ascii=False) + "\n"
                )

            print("Summary generated successfully.")

            time.sleep(2)

        except Exception as error:
            print(f"Error processing {registration_number}: {error}")

    print("\nAll companies processed.")
    print(f"Output saved to: {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
