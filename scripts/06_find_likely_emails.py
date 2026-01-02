import pandas as pd
import requests
import re
from bs4 import BeautifulSoup
from urllib.parse import urljoin

INPUT_PATH = "outputs/final_execs_for_email.csv"
OUTPUT_PATH = "outputs/final_execs_with_emails.csv"
TIMEOUT = 10

EMAIL_REGEX = re.compile(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}")

def get_pages(domain):
    domain = str(domain).strip()
    return [
        domain,
        urljoin(domain, "/contact"),
        urljoin(domain, "/about"),
    ]

def extract_emails(url):
    emails = set()
    try:
        resp = requests.get(url, timeout=TIMEOUT, headers={"User-Agent": "Mozilla/5.0"})
        if resp.status_code != 200:
            return emails
        soup = BeautifulSoup(resp.text, "html.parser")
        text = soup.get_text()
        found = EMAIL_REGEX.findall(text)
        for e in found:
            emails.add(e.lower())
    except Exception:
        pass
    return emails

def infer_name(full_name):
    parts = str(full_name).strip().split()
    if len(parts) == 1:
        return parts[0].lower(), ""
    return parts[0].lower(), parts[-1].lower()

def infer_email_patterns(first, last, domain):
    domain = domain.replace("https://", "").replace("http://", "").strip("/")
    patterns = []
    if first and last:
        patterns.append(f"{first}.{last}@{domain}")
        patterns.append(f"{first}@{domain}")
        patterns.append(f"{first[0]}{last}@{domain}")
        patterns.append(f"{first}{last}@{domain}")
    elif first:
        patterns.append(f"{first}@{domain}")
    return patterns

def find_best_emails(row):
    domain = row["company_domain"]
    full_name = row["full_name"]

    if pd.isna(domain) or str(domain).strip() == "":
        return pd.Series(["", ""])

    first, last = infer_name(full_name)
    found_emails = set()

    for page in get_pages(domain):
        found_emails.update(extract_emails(page))

    found_emails = [
        e for e in found_emails
        if domain.replace("https://", "").replace("http://", "") in e
    ]

    inferred = infer_email_patterns(first, last, domain)

    candidates = []
    candidates.extend(found_emails)
    for email in inferred:
        if email not in candidates:
            candidates.append(email)

    email1 = candidates[0] if len(candidates) > 0 else ""
    email2 = candidates[1] if len(candidates) > 1 else ""

    return pd.Series([email1, email2])

def main():
    df = pd.read_csv(INPUT_PATH)

    df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")

    if "company_website" in df.columns:
        df["company_domain"] = df["company_website"]

    df[["most_likely_email_1", "most_likely_email_2"]] = df.apply(
        find_best_emails, axis=1
    )

    df_final = df[
        (df["most_likely_email_1"] != "") |
        (df["most_likely_email_2"] != "")
    ]

    df_final.to_csv(OUTPUT_PATH, index=False)

    print(f"Final file saved to {OUTPUT_PATH}")
    print(f"Rows before filtering: {df.shape[0]}")
    print(f"Rows after filtering: {df_final.shape[0]}")

if __name__ == "__main__":
    main()
