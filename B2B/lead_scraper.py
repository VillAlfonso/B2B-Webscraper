import requests
import csv

url = "https://remoteok.com/api"

headers = {
    "User-Agent": "Mozilla/5.0",
    "Accept": "application/json"
}

response = requests.get(url, headers=headers)
data = response.json()

leads = []

# First item is metadata, skip it
for job in data[1:]:
    company = job.get("company")
    role = job.get("position")
    tags = job.get("tags", [])

    # We only want marketing-related jobs
    if company and role and any("marketing" in t.lower() for t in tags):
        leads.append([company.strip(), role.strip()])

with open("sample_leads.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["Company", "Role"])
    writer.writerows(leads)

print(f"Saved {len(leads)} leads.")
