"""Read task_audit_workbook.xlsx and write WORKBOOK_NUMBERS.md.

Every published number comes from this file, read off the committed
workbook. Nothing here is in money, and nothing reads column Q or SETTINGS!B4.

The workbook is written by openpyxl, which stores formulas but not their
results. If the file has no stored results (nobody has opened and saved it in
Excel or Google Sheets yet), this script asks LibreOffice, if it is installed,
to recalculate a temporary copy. It never edits the committed workbook. If no
results can be read, it prints a warning and leaves WORKBOOK_NUMBERS.md
untouched. It never writes [FIGURE NEEDED] over real numbers.
"""
import datetime
import os
import shutil
import subprocess
import tempfile

from openpyxl import load_workbook

from chart_3_waterfall import (RECOVERED_CELL, STEP_BAR, STEP_FRACTION, STEP_HOURS, STEP_TASK, WF_FIRST,
                               WF_LAST)

INPUT_XLSX = "task_audit_workbook.xlsx"
OUTPUT_MD = "WORKBOOK_NUMBERS.md"
SHEET = "TASK AUDIT"
FIRST, LAST = 2, 61
NEEDED = "[FIGURE NEEDED]"
QUADRANTS = ["Automate first", "Standardise first", "Batch or template", "Leave alone"]
READ_COLUMNS = "ABCJKLMNOP"  # deliberately excludes Q

SECTIONS = [
    "1. The row count, the number of functions, and the headcount of the illustrative firm",
    "2. Total annual hours across all sixty tasks",
    "3. The top ten tasks by annual hours, with their hours and their share of the total",
    "4. How many tasks hold 80% of the hours, read off column P",
    "5. The count of tasks in each of the four quadrants",
    "6. The top three tasks in the Automate first quadrant, with their hours",
    "7. The three recovery fractions and the hours each top task contributes to the waterfall",
    "8. The total hours remaining after the waterfall's three steps",
]


def has_results(path):
    ws = load_workbook(path, data_only=True)[SHEET]
    formulas = load_workbook(path)[SHEET]
    return any(ws[f"H{r}"].value is not None for r in range(FIRST, LAST + 1)) or not any(
        isinstance(formulas[f"H{r}"].value, str) for r in range(FIRST, LAST + 1))


def recalculated_copy(path):
    """Return a path whose cells carry formula results, or None."""
    if has_results(path):
        return path, "stored results in the workbook"
    soffice = shutil.which("soffice") or shutil.which("libreoffice")
    if not soffice:
        return None, "no stored results and LibreOffice is not installed"
    tmp = tempfile.mkdtemp()
    subprocess.run([soffice, f"-env:UserInstallation=file://{tmp}/profile", "--headless",
                    "--convert-to", "xlsx", "--outdir", tmp, os.path.abspath(path)],
                   check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=180)
    out = os.path.join(tmp, os.path.basename(path))
    return (out, "recalculated by LibreOffice in a temporary copy") if os.path.exists(out) else (
        None, "LibreOffice could not recalculate")


def is_num(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool)


def main():
    source, how = recalculated_copy(INPUT_XLSX)
    if not source:
        print(f"WARNING: {how}. Left {OUTPUT_MD} unchanged.")
        return 0
    rows, headcount, steps, remaining, recovered = [], None, [], None, None
    if source:
        wb = load_workbook(source, data_only=True)
        ws = wb[SHEET]
        for r in range(FIRST, LAST + 1):
            if ws[f"A{r}"].value is not None:
                rows.append({c: ws[f"{c}{r}"].value for c in READ_COLUMNS})
        headcount = wb["SETTINGS"]["B8"].value  # B4 is never read
        # Chart 3 helper cells on TASK AUDIT: fraction, task, task hours, hours recovered.
        for r in range(WF_FIRST + 1, WF_LAST):
            steps.append({k: ws[f"{c}{r}"].value for k, c in
                          (("fraction", STEP_FRACTION), ("task", STEP_TASK),
                           ("task_hours", STEP_HOURS), ("recovered", STEP_BAR))})
        remaining = ws[f"{STEP_BAR}{WF_LAST}"].value
        recovered = ws[RECOVERED_CELL].value
    filled = [r for r in rows if is_num(r["J"])]
    by_rank = sorted(filled, key=lambda r: r["N"])
    complete = len(filled) == 60

    out = ["# WORKBOOK_NUMBERS", ""]
    if not complete:
        out += [f"> **NOT READY.** Only {len(filled)} of 60 rows have annual hours "
                f"(`illustrative_values.csv` values not filled yet). Use {NEEDED} until this line is gone.", ""]
    out += [f"Illustrative. Read off the committed workbook ({how}) on {datetime.date.today().isoformat()}. "
            "The task list and every value are inputs Beagle AI chose for an example 14 person home "
            "services firm, not measurements of any real business. Hours only.", ""]

    out += [f"## {SECTIONS[0]}", "",
            f"- Rows on TASK AUDIT (IDs in column A): {len(rows) or NEEDED}",
            f"- Rows with annual hours (column J): {len(filled)}",
            f"- Functions (column B): {len({r['B'] for r in rows}) or NEEDED}",
            f"- Headcount (SETTINGS!B8): {headcount if headcount is not None else NEEDED}", ""]
    total = round(sum(r["J"] for r in filled), 1) if filled else None
    out += [f"## {SECTIONS[1]}", "",
            f"- {total if complete else NEEDED} hours (sum of column J, the range column O divides by)", ""]
    out += [f"## {SECTIONS[2]}", ""]
    if complete:
        out += ["| Rank (N) | ID | Task (C) | Annual hours (J) | Share (O) | Quadrant (M) |",
                "|---|---|---|---|---|---|"]
        out += [f"| {r['N']} | {r['A']} | {r['C']} | {r['J']} | {r['O']:.1%} | {r['M']} |"
                for r in by_rank[:10]]
    else:
        out += [f"- {NEEDED}"]
    out += [""]
    cross = next((r["N"] for r in by_rank if is_num(r["P"]) and r["P"] >= 0.8), None)
    out += [f"## {SECTIONS[3]}", "", f"- {cross if complete and cross else NEEDED} tasks", ""]
    out += [f"## {SECTIONS[4]}", ""]
    out += [f"- {q}: {sum(1 for r in filled if r['M'] == q) if complete else NEEDED}" for q in QUADRANTS]
    out += [""]
    auto = [r for r in by_rank if r["M"] == "Automate first"][:3]
    out += [f"## {SECTIONS[5]}", ""]
    out += ([f"- {r['A']} {r['C']}: {r['J']} hours" for r in auto] if complete and auto else [f"- {NEEDED}"])
    out += [""]
    out += [f"## {SECTIONS[6]}", ""]
    steps_ok = complete and len(steps) == 3 and all(is_num(st["fraction"]) and is_num(st["recovered"])
                                                    for st in steps)
    if steps_ok:
        out += ["Fractions read off the ASSUMPTIONS sheet (column C, rows 68 to 70). Hours recovered = "
                "the task's annual hours x the fraction, rounded to one decimal, read off the chart 3 "
                "helper cells on TASK AUDIT.", "",
                "| Step | Task (Automate first, in rank order) | Annual hours (J) | Recovery fraction | Hours recovered |",
                "|---|---|---|---|---|"]
        out += [f"| {i} | {st['task']} | {st['task_hours']} | {st['fraction']:g} ({st['fraction']:.0%}) | "
                f"{st['recovered']} |" for i, st in enumerate(steps, start=1)]
        out += ["", f"- Total hours recovered by the three steps: "
                f"{recovered if is_num(recovered) else NEEDED}"]
    else:
        out += [f"- {NEEDED}: the recovery fractions on ASSUMPTIONS are blank or could not be read."]
    out += [""]
    out += [f"## {SECTIONS[7]}", "",
            f"- {remaining if steps_ok and is_num(remaining) else NEEDED} hours remaining "
            "(total annual hours minus the three steps)", ""]
    with open(OUTPUT_MD, "w", encoding="utf-8") as fh:
        fh.write("\n".join(out))
    print(f"Wrote {OUTPUT_MD}: {len(filled)} of {len(rows)} rows with hours ({how}).")


if __name__ == "__main__":
    main()


