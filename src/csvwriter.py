import csv
import os

def write_csv(headlines: list[list[str]], hrefList: list[str]):
    folder = "data"
    os.makedirs(folder, exist_ok=True)

    filename = "output.csv"
    full_path = os.path.join(folder, filename)
    
    # Define headers (fieldnames for DictWriter)
    header = ["Title", "Headline", "Description", "Time ago", "Link"]

    with open(full_path, mode="w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=header)
        writer.writeheader()

        # we're adding a safety measure if the if... else checker
        # this checks if the list[] aka row len > 0 meaning that it for sure
        # can cover the 0th index then we go ahead and add that row[0] to title.
        # etc..........
        for row, href in zip(headlines, hrefList):
            writer.writerow({
                "Title": row[0] if len(row) > 0 else "",
                "Headline": row[1] if len(row) > 1 else "",
                "Description": row[2] if len(row) > 2 else "",
                "Time ago": row[3] if len(row) > 3 else "",
                "Link": href
            })

















