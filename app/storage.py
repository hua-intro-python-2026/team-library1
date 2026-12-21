"""Load and save the team's records in data/records.csv."""
import csv
def load_records(path):
    """Return the records in the CSV file at path; skip rows whose numbers cannot be converted.""" 
    records= []
    with open(path,encoding="utf-8",newline="")as f:
        for row in csv.DictReader (f):
            try:
                row["days_kept"]=int(row["days_kept"])
            except ValueError:
                continue
            records.append(row)
    return records
            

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
