"""Build average US college tuition, fees, room and board since 1963-64 from the National Center for
Education Statistics' Digest of Education Statistics, table 330.10.

Writes data/tuition-by-year.csv (headline tuition, one row per academic year) and data/charges.csv
(every figure in the table, long format). Needs openpyxl. Run: python3 scripts/build.py
"""
import csv
import datetime
import io
import re
import urllib.error
import urllib.request
from pathlib import Path

import openpyxl

ROOT = Path(__file__).resolve().parent.parent
URL = "https://nces.ed.gov/programs/digest/d{yy}/tables/xls/tabn330.10.xlsx"
UA = {"User-Agent": "DataHub (+https://datahub.io)"}
BLOCKS = {"All institutions": "All", "Public institutions": "Public", "Private institutions": "Private",
          "Nonprofit": "Private nonprofit", "For-profit": "Private for-profit"}
CHARGES = ["Total", "Tuition and fees", "Room", "Board"]  # the table's order
LEVELS = ["All", "4-year", "2-year"]


def latest():
    """The Digest has a new edition about once a year: take the newest that exists, never older than 2024."""
    for yy in range(datetime.date.today().year % 100 + 1, 23, -1):
        try:
            data = urllib.request.urlopen(urllib.request.Request(URL.format(yy=yy), headers=UA), timeout=60).read()
        except urllib.error.HTTPError as e:
            if e.code == 404:
                continue
            raise
        if data[:2] == b"PK":
            return yy, data
    raise SystemExit("no edition of the table found")


def number(v):
    s = re.sub(r"[$,\s]", "", str(v if v is not None else ""))
    s = re.sub(r"\\.*?\\", "", s)
    return int(float(s)) if re.fullmatch(r"\d+(\.\d+)?", s) else ""


def main():
    yy, data = latest()
    sheet = openpyxl.load_workbook(io.BytesIO(data), data_only=True).worksheets[0]
    rows = [[c for c in r] for r in sheet.iter_rows(values_only=True)]
    flat = lambda c: re.sub(r"\s+", " ", re.sub(r"\\.*?\\", "", str(c or ""))).strip()
    assert "tuition, fees, room, and" in rows[0][0], rows[0][0]
    dollars = flat(rows[1][13])
    assert flat(rows[1][1]) == "Current dollars" and dollars.startswith("Constant 20"), rows[1]
    for i, start in enumerate((1, 4, 7, 10)):
        assert flat(rows[2][start]).lower().startswith(("total", "tuition", "dormitory", "board")[i]), rows[2]
        assert flat(rows[2][start]) == flat(rows[2][start + 12])
    long, block = [], None
    for r in rows[5:]:
        label = re.sub(r"\\.*?\\", "", str(r[0] or "")).strip()
        if label in BLOCKS:
            block = BLOCKS[label]
            continue
        m = re.fullmatch(r"(\d{4})-(\d{2}|\d{4})", label)
        if not m:
            assert not label or block is None or r[1] is None, label
            continue
        year = f"{m[1]}-{m[2][-2:]}"
        for i, charge in enumerate(CHARGES):
            for j, level in enumerate(LEVELS):
                c = 1 + 3 * i + j
                long.append({"academic_year": year, "start_year": int(m[1]), "control": block, "level": level, "charge": charge,
                             "current_dollars": number(r[c]), "constant_dollars": number(r[c + 12])})
    assert {x["control"] for x in long} == set(BLOCKS.values()), {x["control"] for x in long}
    get = {(x["start_year"], x["control"], x["level"], x["charge"]): x for x in long}
    assert len(get) == len(long)
    for x in long:  # the parts add up to the total, give or take rounding
        if x["charge"] == "Total" and x["current_dollars"] != "":
            parts = [get[(x["start_year"], x["control"], x["level"], c)]["current_dollars"] for c in CHARGES[1:]]
            assert "" in parts or abs(sum(parts) - x["current_dollars"]) <= 3, x
    years = sorted({x["start_year"] for x in long})
    assert years[0] == 1963 and len(years) >= 57
    wide = []
    for y in years:
        row = {"academic_year": f"{y}-{(y + 1) % 100:02d}", "start_year": y}
        for name, c, l in (("public_4_year", "Public", "4-year"), ("public_2_year", "Public", "2-year"),
                           ("private_nonprofit_4_year", "Private nonprofit", "4-year"), ("private_for_profit_4_year", "Private for-profit", "4-year")):
            x = get.get((y, c, l, "Tuition and fees"), {})
            row[name] = x.get("current_dollars", "")
            row[name + "_real"] = x.get("constant_dollars", "")
        wide.append(row)
    for name, out in (("tuition-by-year", wide), ("charges", long)):
        with open(ROOT / "data" / f"{name}.csv", "w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=list(out[0]), lineterminator="\n")
            w.writeheader()
            w.writerows(out)
    print(f"Digest 20{yy}: {len(wide)} years to {wide[-1]['academic_year']}, {len(long)} rows, {dollars}")


if __name__ == "__main__":
    main()
