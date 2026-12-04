"""Check that illustrative_values.csv and assumptions.md say the same thing.

Report only: this script never edits either file. It prints three lists:

1. Values that appear in one file and not the other.
2. Values that appear in both files with different numbers.
3. Lines of assumptions.md that state or imply a money figure.

It exits 0 when all three lists are empty and 1 when it finds anything.

How assumptions.md is read: any Markdown table row that contains a task id
(T01 to T60). Column headers are matched by keyword: "minute" for minutes per
occurrence, "how many", "times" or "frequency" for how many times, "per" or
"period" for the period, and "variab" for the variability score. A task id that
appears outside a readable table is listed so it can be checked by eye.
"""
import csv
import re
import sys

VALUES_CSV = "illustrative_values.csv"
ASSUMPTIONS_MD = "assumptions.md"

FIELDS = ["minutes_per_occurrence", "how_many_times", "per", "variability_score"]
TASK_ID = re.compile(r"\bT(0[1-9]|[1-5][0-9]|60)\b")
# Words that state or imply money. Listed here only so they can be found.
MONEY_PATTERN = re.compile(
    r"[$£€₹]|\b(cost|costs|rate|rates|saving|savings|saved|save|payback|roi|"
    r"worth|dollars?|wage|wages|salary|salaries|revenue|profit)\b",
    re.IGNORECASE,
)


def field_for_header(header):
    h = header.strip().lower()
    if "variab" in h:
        return "variability_score"
    if "minute" in h:
        return "minutes_per_occurrence"
    if "how many" in h or h in ("times", "count", "frequency") or h.startswith("frequency"):
        return "how_many_times"
    if h in ("per", "period", "per period"):
        return "per"
    return None


def normalise(field, value):
    value = value.strip().strip("*_`").strip()
    if value == "":
        return ""
    if field == "per":
        return value.lower()
    try:
        number = float(value.replace(",", ""))
    except ValueError:
        return value.lower()
    return str(int(number)) if number.is_integer() else str(number)


def read_csv_values(path):
    values = {}
    with open(path, newline="", encoding="utf-8") as fh:
        for row in csv.DictReader(fh):
            for field in FIELDS:
                v = normalise(field, row.get(field, ""))
                if v:
                    values[(row["id"], field)] = v
    return values


def split_row(line):
    return [cell.strip() for cell in line.strip().strip("|").split("|")]


def read_assumption_values(path):
    values, unreadable, money_lines = {}, set(), []
    header_map = None
    with open(path, encoding="utf-8") as fh:
        lines = fh.read().splitlines()
    for number, line in enumerate(lines, start=1):
        if MONEY_PATTERN.search(line):
            money_lines.append((number, line.strip()))
        stripped = line.strip()
        is_table_row = stripped.startswith("|")
        if not is_table_row:
            header_map = None
            for match in TASK_ID.finditer(line):
                unreadable.add(match.group(0))
            continue
        cells = split_row(stripped)
        if all(re.fullmatch(r":?-{3,}:?", c) for c in cells if c):
            continue
        ids = [c for c in cells if TASK_ID.fullmatch(c.strip("*_` "))]
        if not ids:
            header_map = {i: field_for_header(c) for i, c in enumerate(cells)}
            continue
        task_id = ids[0].strip("*_` ")
        if not header_map or not any(header_map.values()):
            unreadable.add(task_id)
            continue
        for i, cell in enumerate(cells):
            field = header_map.get(i)
            if field:
                v = normalise(field, cell)
                if v and "figure needed" not in v:
                    values[(task_id, field)] = v
    unreadable -= {key[0] for key in values}
    return values, sorted(unreadable), money_lines


def main():
    csv_values = read_csv_values(VALUES_CSV)
    md_values, unreadable, money_lines = read_assumption_values(ASSUMPTIONS_MD)

    only_csv = sorted(k for k in csv_values if k not in md_values)
    only_md = sorted(k for k in md_values if k not in csv_values)
    different = sorted(k for k in csv_values if k in md_values and csv_values[k] != md_values[k])

    print(f"Checked {len(csv_values)} values in {VALUES_CSV} and {len(md_values)} in {ASSUMPTIONS_MD}.")
    print()
    print(f"1. In one file and not the other ({len(only_csv) + len(only_md)}):")
    for task_id, field in only_csv:
        print(f"   {task_id} {field} = {csv_values[(task_id, field)]} is in {VALUES_CSV} but not in {ASSUMPTIONS_MD}")
    for task_id, field in only_md:
        print(f"   {task_id} {field} = {md_values[(task_id, field)]} is in {ASSUMPTIONS_MD} but not in {VALUES_CSV}")
    print()
    print(f"2. In both with different numbers ({len(different)}):")
    for key in different:
        print(f"   {key[0]} {key[1]}: {VALUES_CSV} says {csv_values[key]}, {ASSUMPTIONS_MD} says {md_values[key]}")
    print()
    print(f"3. Lines of {ASSUMPTIONS_MD} that state or imply money ({len(money_lines)}):")
    for number, line in money_lines:
        print(f"   line {number}: {line}")
    if unreadable:
        print()
        print("Task ids mentioned outside a readable table, check these by eye: " + ", ".join(unreadable))

    found = only_csv or only_md or different or money_lines
    print()
    print("RESULT: mismatches found, see above." if found else "RESULT: clean. Both files say the same thing.")
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main())
