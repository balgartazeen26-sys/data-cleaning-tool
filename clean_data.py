import csv

print("=== Medicine Data Cleaning Tool ===")

# 1. Read messy data
with open("sample.csv", "r") as f:
    rows = list(csv.DictReader(f))

print(f"Total rows before cleaning: {len(rows)}")

# 2. Clean data
cleaned = []
seen = set()
expired = 0
expiring_soon = 0

for r in rows:
    name = r["name"].strip().title()  # Fix CAPS / spaces
    if name == "" or name in seen:  # Remove empty + duplicates
        continue
    seen.add(name)

    # Fill missing price
    if r["price"] == "" or r["price"] == "NA":
        r["price"] = "0"

    # Fix price format - remove Rs, commas
    r["price"] = r["price"].replace("Rs.", "").replace(",", "").strip()
    r["name"] = name

    # Count expired
    if "2024" in r["expiry"] or "2025" in r["expiry"]:
        expired += 1
    if "2026-01" in r["expiry"] or "2026-02" in r["expiry"]:
        expiring_soon += 1

    cleaned.append(r)

# 3. Save clean file
with open("cleaned.csv", "w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=["name", "price", "expiry"])
    writer.writeheader()
    writer.writerows(cleaned)

# 4. Report
print(f"Total rows after cleaning: {len(cleaned)}")
print(f"Duplicates removed: {len(rows) - len(cleaned)}")
print(f"Expired medicines: {expired}")
print(f"Expiring soon: {expiring_soon}")
print("Clean file saved as cleaned.csv ✅")
