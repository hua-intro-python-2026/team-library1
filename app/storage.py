"""Load and save the team's records in data/records.csv."""
import csv

def save_records(records, path):
    """Writes the header and one line per record. Returns the number of records written."""
    counter=0
    with open(path,"w", encoding="utf-8", newline="") as f:
        line=csv.DictWriter(f, fieldnames=["title", "member", "days_kept"])
        line.writeheader()
        for d in records:
            line.writerow(d)
            counter+=1
    return counter
