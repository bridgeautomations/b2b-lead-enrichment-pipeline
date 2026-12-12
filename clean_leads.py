import csv
import os
import re
import sys

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
SEEN_FILE = os.path.join(SCRIPT_DIR, "seen_emails.txt")
DEFAULT_OUTPUT = os.path.join(SCRIPT_DIR, "instantly_ready_leads.csv")

BAD_INDUSTRIES = {
    "construction", "design", "architecture & planning", "building materials",
    "furniture", "automotive", "apparel & fashion", "textiles",
    "mechanical or industrial engineering", "marketing & advertising",
    "information technology & services", "computer software"
}

def clean_company(name: str) -> str:
    if not name:
        return ""
    if name.count("&") > 1:
        parts = [p.strip() for p in name.split("&")]
        name = f"{parts[0]} & {parts[1]}"
    name = re.sub(
        r",?\s*\b(llc|l\.l\.c\.|ltd|limited|inc|incorporated|plc|corp|corporation|holdings)\b\.?",
        "",
        name,
        flags=re.IGNORECASE,
    )
    return re.sub(r"\s+", " ", name).strip(" -|,")

def clean_csv(input_file: str, output_file: str = DEFAULT_OUTPUT):
    seen_emails = set()
    if os.path.exists(SEEN_FILE):
        with open(SEEN_FILE, "r", encoding="utf-8") as sf:
            seen_emails = {line.strip().lower() for line in sf if line.strip()}

    cleaned_rows = []
    new_emails = []
    skipped = 0

    with open(input_file, mode="r", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        fieldnames = reader.fieldnames or []
        for row in reader:
            email = (row.get("email") or "").strip().lower()
            industry = (row.get("industry") or "").strip().lower()
            if not email or email in seen_emails or industry in BAD_INDUSTRIES:
                skipped += 1
                continue
            seen_emails.add(email)
            new_emails.append(email)
            row["company_name"] = clean_company(row.get("company_name", ""))
            cleaned_rows.append(row)

    with open(output_file, mode="w", encoding="utf-8", newline="") as out_f:
        writer = csv.DictWriter(out_f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(cleaned_rows)

    if new_emails:
        with open(SEEN_FILE, "a", encoding="utf-8") as sf:
            for e in new_emails:
                sf.write(e + "\n")

    print(f"Done: {len(cleaned_rows)} clean leads saved to {output_file} ({skipped} duplicates/irrelevant skipped).")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python3 clean_leads.py /path/to/your_apify_export.csv")
    else:
        clean_csv(sys.argv[1])