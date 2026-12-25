import csv
import json
from pathlib import Path

data = json.loads(Path("invoice.json").read_text(encoding="utf-8"))
for number, table in enumerate(data["tables"], start=1):
    rows = [[""] * table["n_cols"] for _ in range(table["n_rows"])]
    for cell in table["cells"]:
        rows[cell["r"]][cell["c"]] = cell["text"]

    path = Path(f"table-{number}.csv")
    with path.open("w", encoding="utf-8-sig", newline="") as file:
        csv.writer(file, delimiter=";").writerows(rows)
    print(path, table["n_rows"], "×", table["n_cols"])
