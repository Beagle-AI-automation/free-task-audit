"""Build task_audit_workbook.xlsx from illustrative_values.csv.

The task names and values in the CSV are illustrative inputs Beagle AI chose
and published for an example 14 person firm, not measurements of any real
business. Everything in this workbook is in hours.

Formulas in columns H to Q follow the workbook spec.
H, I, K and M add input guards after test runs by a first-time user:
text in E or F, a Per that is not on the list, a score outside 1 to 5, or
minutes that are not a whole number above 0 used to turn N, O and P into
#VALUE! or #N/A. Now a bad or blank input leaves that row blank instead, and
the rest of the sheet keeps working. The guards add only ISNUMBER and NOT to
the allowed functions (IF, OR, AND, VLOOKUP, RANK, COUNTIF, SUMIF, SUM, ROUND).
No IFS, XLOOKUP, LET, dynamic arrays, named ranges or macros, so the file
behaves the same in Excel and Google Sheets. Every formula returns "" when
its inputs are blank. Rows 2 to 61 hold the illustrative example. Rows 62 to
81 are blank and ready to type into, with the same formulas and checks.
"""
import csv
import datetime
import os
import re
import zipfile

from openpyxl import Workbook
from openpyxl.comments import Comment
from openpyxl.formatting.rule import CellIsRule
from openpyxl.styles import Alignment, Border, Font, PatternFill, Protection, Side
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation

from chart_1_pareto import FIRST as FIRST_ROW, LAST as LAST_ROW, add_chart_1
from chart_2_quadrant import QUADRANT_COLOURS, add_chart_2
from chart_3_waterfall import add_chart_3, add_recovery_fractions

INPUT_CSV = "illustrative_values.csv"
ASSUMPTIONS_MD = "assumptions.md"
SHEET_COPY_MD = "sheet_copy.md"
OUTPUT_XLSX = "task_audit_workbook.xlsx"

SHEET_ORDER = ["START HERE", "TASK AUDIT", "HOW TO SCORE", "ASSUMPTIONS", "SETTINGS"]

TASK_AUDIT_HEADERS = [
    "ID", "Function", "Recurring task", "Who does it", "Minutes per occurrence",
    "How many times", "Per", "Times per year", "Annual minutes", "Annual hours",
    "Volume score 1 to 5", "Variability score 1 to 5", "Quadrant", "Rank by hours",
    "Share of total hours", "Cumulative share", "Your cost of time optional", "Notes",
]
COLUMN_WIDTHS = [7, 30, 40, 20, 14, 12, 10, 12, 12, 11, 12, 13, 20, 10, 12, 12, 16, 30]
UNLOCKED_TASK_AUDIT_COLUMNS = ["C", "D", "E", "F", "G", "L", "R"]
PREFILLED_COLUMNS = ["C", "E", "F", "G", "L"]  # illustrative values shown grey italic

# Workbook spec, TASK AUDIT sheet; {r} is the row number. J and Q are
# verbatim. N, O and P are the spec formulas with the range extended through
# the blank rows. H, I, K and M carry input guards (see the docstring): H is
# blank unless F is a number above 0 and G is on the SETTINGS period list; I is
# blank unless E is a whole number above 0 (ROUND($E,0)=$E, guarded by
# ISNUMBER so text does not become #VALUE!); K and M are blank when J is blank;
# M is blank unless L is a number from 1 to 5. For valid inputs every result is
# the same as the spec formula. Ranges run through the blank rows.
FORMULAS = {
    "H": ('=IF(OR(NOT(ISNUMBER($F{r})),COUNTIF(SETTINGS!$D$4:$D$8,$G{r})=0),"",'
          'IF($F{r}>0,$F{r}*VLOOKUP($G{r},SETTINGS!$D$4:$E$8,2,FALSE),""))'),
    "I": ('=IF(OR($H{r}="",NOT(ISNUMBER($E{r}))),"",'
          'IF(OR($E{r}<=0,ROUND($E{r},0)<>$E{r}),"",$E{r}*$H{r}))'),
    "J": '=IF($I{r}="","",ROUND($I{r}/60,1))',
    "K": '=IF($J{r}="","",IF($H{r}>=1000,5,IF($H{r}>=250,4,IF($H{r}>=52,3,IF($H{r}>=12,2,1)))))',
    "M": ('=IF(OR($K{r}="",NOT(ISNUMBER($L{r}))),"",IF(OR($L{r}<1,$L{r}>5),"",'
          'IF($K{r}>=4,IF($L{r}>=4,"Standardise first","Automate first"),'
          'IF($L{r}>=4,"Leave alone","Batch or template"))))'),
    "N": '=IF($J{r}="","",RANK($J{r},$J$2:$J${last})+COUNTIF($J$2:$J{r},$J{r})-1)',
    "O": '=IF($J{r}="","",$J{r}/SUM($J$2:$J${last}))',
    "P": '=IF($J{r}="","",SUMIF($N$2:$N${last},"<="&$N{r},$O$2:$O${last}))',
    "Q": '=IF(OR($J{r}="",SETTINGS!$B$4=""),"",$J{r}*SETTINGS!$B$4)',
}
NUMBER_FORMATS = {"J": "0.0", "O": "0.0%", "P": "0.0%"}
Q_NOTE = "Only you can fill this in. We do not supply a rate."
PERIOD_LIST = '"Day,Week,Month,Quarter,Year"'

ASSUMPTIONS_HEADING = (
    "Illustrative. These are our assumptions for an example 14 person firm, "
    "not measurements of any real business. Replace them with your own."
)
RATE_LABEL = (
    "Loaded hourly rate. Your number. Leave it blank and the workbook still works, "
    "because every result is in hours"
)
RATE_NOTE = (
    "Only column Q reads this cell. No chart and no ranking column reads it or column Q, "
    "and the order of the ranking does not change when you add a rate. We do not supply a rate."
)
ROLES = ["Office manager", "Scheduler", "Estimator", "Field technician", "Owner"]
PERIODS = [
    ("Day", 260, "5 working days x 52 weeks = 260"),
    ("Week", 52, "52 weeks in a year = 52"),
    ("Month", 12, "12 months in a year = 12"),
    ("Quarter", 4, "4 quarters in a year = 4"),
    ("Year", 1, "once a year = 1"),
]

# Reader input cells white with a visible border; locked cells light grey, no border.
WHITE = PatternFill("solid", fgColor="FFFFFF")
GREY = PatternFill("solid", fgColor="EEEEEE")
THIN = Side(style="thin", color="7F7F7F")
BOX = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)
PREFILLED_FONT = Font(italic=True, color="808080")


def read_rows(path):
    with open(path, newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def number(value):
    value = (value or "").strip()
    if value == "":
        return None
    try:
        return int(value)
    except ValueError:
        return float(value)


def text(value):
    value = (value or "").strip()
    return value or None


def unlock(cell):
    cell.protection = Protection(locked=False)


def reader_input(cell):
    unlock(cell)
    cell.fill, cell.border = WHITE, BOX


def locked_grey(cell):
    cell.protection = Protection(locked=True)
    cell.fill, cell.border = GREY, Border()


def protect(ws, allow_row_delete=False):
    ws.protection.sheet = True
    if allow_row_delete:
        ws.protection.deleteRows = False


def build_task_audit(ws, rows):
    for col, header in enumerate(TASK_AUDIT_HEADERS, start=1):
        cell = ws.cell(row=1, column=col, value=header)
        cell.font = Font(bold=True)
        cell.alignment = Alignment(wrap_text=True, vertical="top")
        locked_grey(cell)
    ws.row_dimensions[1].height = 45
    ws["Q1"].comment = Comment(Q_NOTE, "Beagle")
    for offset, row in enumerate(rows[: LAST_ROW - FIRST_ROW + 1]):
        r = FIRST_ROW + offset
        ws.cell(row=r, column=1, value=row["id"])
        ws.cell(row=r, column=2, value=row["function"])
        prefilled = {
            "C": text(row.get("recurring_task")),
            "D": text(row.get("who_does_it")),
            "E": number(row.get("minutes_per_occurrence")),
            "F": number(row.get("how_many_times")),
            "G": text(row.get("per")),
            "L": number(row.get("variability_score")),
        }
        for letter, value in prefilled.items():
            ws[f"{letter}{r}"] = value
            if value is not None and letter in PREFILLED_COLUMNS:
                ws[f"{letter}{r}"].font = PREFILLED_FONT
    for r in range(FIRST_ROW, LAST_ROW + 1):
        for letter, formula in FORMULAS.items():
            ws[f"{letter}{r}"] = formula.format(r=r, last=LAST_ROW)
        for letter, fmt in NUMBER_FORMATS.items():
            ws[f"{letter}{r}"].number_format = fmt
        for col in range(1, len(TASK_AUDIT_HEADERS) + 1):
            letter = get_column_letter(col)
            if letter in UNLOCKED_TASK_AUDIT_COLUMNS:
                reader_input(ws[f"{letter}{r}"])
            else:
                locked_grey(ws[f"{letter}{r}"])
    for col, width in enumerate(COLUMN_WIDTHS, start=1):
        ws.column_dimensions[get_column_letter(col)].width = width
    ws.freeze_panes = "C2"

    # Every reader input that feeds a formula rejects a wrong entry as it is
    # typed (errorStyle stop). A paste can still get past validation, which is
    # why H, I, K and M also guard their inputs.
    rules = [
        ("D", DataValidation(type="list", formula1="SETTINGS!$B$12:$B$20", allow_blank=True,
                             errorTitle="Who does it",
                             error="Pick a role from the list. Edit the list on SETTINGS, B12 to B20.")),
        ("G", DataValidation(type="list", formula1=PERIOD_LIST, allow_blank=True,
                             errorTitle="Per",
                             error="Pick Day, Week, Month, Quarter or Year from the list.")),
        ("E", DataValidation(type="whole", operator="greaterThan", formula1="0", allow_blank=True,
                             errorTitle="Minutes per occurrence",
                             error="Type a whole number of minutes greater than 0, for example 5.")),
        ("F", DataValidation(type="decimal", operator="greaterThan", formula1="0", allow_blank=True,
                             errorTitle="How many times",
                             error="Type a number greater than 0, for example 3, then pick Per.")),
        ("L", DataValidation(type="whole", operator="between", formula1="1", formula2="5", allow_blank=True,
                             errorTitle="Variability score",
                             error="Type a whole number from 1 to 5. HOW TO SCORE explains it.")),
    ]
    for column, rule in rules:
        rule.showErrorMessage = True
        rule.errorStyle = "stop"
        rule.add(f"{column}{FIRST_ROW}:{column}{LAST_ROW}")
        ws.add_data_validation(rule)

    # Column M: four fills, the same colours as the quadrant chart.
    for label, colour in QUADRANT_COLOURS.items():
        ws.conditional_formatting.add(
            f"M{FIRST_ROW}:M{LAST_ROW}",
            CellIsRule(operator="equal", formula=[f'"{label}"'],
                       fill=PatternFill("solid", start_color=colour, end_color=colour),
                       font=Font(color="FFFFFF", bold=True)))


def build_settings(ws):
    ws["A4"] = RATE_LABEL
    ws["A5"] = RATE_NOTE
    ws["A6"] = "Working weeks per year"
    ws["B6"] = 48
    ws["A8"] = "Headcount"
    ws["B8"] = 14
    ws["A11"] = "Roles in the illustrative firm"
    for i, role in enumerate(ROLES):
        ws.cell(row=12 + i, column=2, value=role)
    ws["D3"], ws["E3"], ws["F3"] = "Per", "Times per year", "How we got it"
    for i, (period, times, arithmetic) in enumerate(PERIODS):
        ws.cell(row=4 + i, column=4, value=period)
        ws.cell(row=4 + i, column=5, value=times)
        ws.cell(row=4 + i, column=6, value=arithmetic)
    for row in ws.iter_rows(min_row=1, max_row=20, min_col=1, max_col=6):
        for cell in row:
            locked_grey(cell)
    for ref in ["B4", "B6", "B8"] + [f"B{r}" for r in range(12, 21)]:
        reader_input(ws[ref])
    for ref in ("A4", "A5"):
        ws[ref].alignment = Alignment(wrap_text=True, vertical="top")
    ws.column_dimensions["A"].width = 60
    ws.column_dimensions["B"].width = 18
    ws.column_dimensions["F"].width = 34


def read_sheet_copy(path, heading):
    """Return the lines under one '## heading' of sheet_copy.md, blank lines dropped.
    A line wrapped in ** is returned with a bold flag."""
    lines, inside = [], False
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            line = line.rstrip("\n")
            if line.startswith("## "):
                inside = line[3:].strip() == heading
                continue
            if inside and line.strip():
                text_line = line.strip()
                bold = text_line.startswith("**") and text_line.endswith("**")
                lines.append((text_line.strip("*") if bold else text_line, bold))
    return lines


def build_text_sheet(ws, heading, path=SHEET_COPY_MD):
    ws["A1"] = heading
    ws["A1"].font = Font(bold=True, size=14)
    lines = read_sheet_copy(path, heading) or [("STUB", False)]
    for i, (line, bold) in enumerate(lines, start=3):
        ws[f"A{i}"] = line
        ws[f"A{i}"].alignment = Alignment(wrap_text=True, vertical="top")
        if bold:
            ws[f"A{i}"].font = Font(bold=True)
    ws.column_dimensions["A"].width = 110


def read_assumption_rows(path):
    """Parse the task table of assumptions.md: the Markdown table row whose first
    cell is a task id (T01 to T60). Returns (header cells, list of row cells).
    Nothing is hard-coded here; blank cells stay blank."""
    header, rows = None, []
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if not line.startswith("|"):
                continue
            cells = [c.strip() for c in line.strip("|").split("|")]
            if cells[0] == "ID" and "Recurring task" in cells:
                if header is not None:
                    break  # a later, narrower table (variability scores): stop at the main table
                header = cells
            elif header and len(cells) == len(header) and re.fullmatch(r"T\d\d", cells[0]):
                rows.append(cells)
    if header is None:
        raise SystemExit("assumptions.md: task table with an ID column not found")
    return header, rows


def build_assumptions_sheet(ws, heading, md_path):
    header, rows = read_assumption_rows(md_path)
    ws["A1"] = heading
    ws["A1"].font = Font(bold=True)
    top = 3  # row 2 stays empty
    numeric = {"Minutes per occurrence", "How many times", "Variability score"}
    for col, name in enumerate(header, start=1):
        cell = ws.cell(row=top, column=col, value=name)
        cell.font = Font(bold=True)
        cell.alignment = Alignment(wrap_text=True, vertical="top")
    for i, cells in enumerate(rows, start=top + 1):
        for col, (name, value) in enumerate(zip(header, cells), start=1):
            if value == "":
                continue
            ws.cell(row=i, column=col, value=number(value) if name in numeric else value)
            if name == "Why this figure":
                ws.cell(row=i, column=col).alignment = Alignment(wrap_text=True, vertical="top")
    widths = [7, 28, 38, 18, 13, 11, 9, 11, 90]
    for col, width in enumerate(widths[: len(header)], start=1):
        ws.column_dimensions[get_column_letter(col)].width = width
    ws.freeze_panes = f"A{top + 1}"
    return len(rows)


FIXED_TIMESTAMP = datetime.datetime(2026, 11, 16, 0, 0, 0)


def make_deterministic(path):
    """Rewrite the saved xlsx with fixed zip entry times and the fixed document
    dates, so rerunning run_all.sh on unchanged inputs leaves git clean. Only the
    zip metadata and docProps/core.xml dates change; every sheet is copied byte
    for byte."""
    stamp = FIXED_TIMESTAMP.strftime("%Y-%m-%dT%H:%M:%SZ")
    tmp = path + ".tmp"
    with zipfile.ZipFile(path) as src, zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as dst:
        for item in src.infolist():
            data = src.read(item.filename)
            if item.filename == "docProps/core.xml":
                data = re.sub(rb"(<dcterms:(?:created|modified)[^>]*>)[^<]*(</dcterms:)",
                              lambda m: m.group(1) + stamp.encode() + m.group(2), data)
            info = zipfile.ZipInfo(item.filename, date_time=(1980, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = item.external_attr
            dst.writestr(info, data)
    os.replace(tmp, path)


def main():
    rows = read_rows(INPUT_CSV)
    wb = Workbook()
    wb.remove(wb.active)
    sheets = {name: wb.create_sheet(name) for name in SHEET_ORDER}
    build_text_sheet(sheets["START HERE"], "START HERE")
    build_task_audit(sheets["TASK AUDIT"], rows)
    build_text_sheet(sheets["HOW TO SCORE"], "HOW TO SCORE")
    n_assumptions = build_assumptions_sheet(sheets["ASSUMPTIONS"], ASSUMPTIONS_HEADING, ASSUMPTIONS_MD)
    add_recovery_fractions(sheets["ASSUMPTIONS"], ASSUMPTIONS_MD)
    build_settings(sheets["SETTINGS"])
    add_chart_1(sheets["TASK AUDIT"])
    add_chart_2(sheets["TASK AUDIT"])
    add_chart_3(sheets["TASK AUDIT"])
    for name, ws in sheets.items():
        protect(ws, allow_row_delete=(name == "TASK AUDIT"))
    wb.calculation.fullCalcOnLoad = True  # openpyxl stores no results; recalculate on open
    wb.active = SHEET_ORDER.index("TASK AUDIT")
    # Fixed document dates so an unchanged rebuild gives an unchanged file.
    wb.properties.created = wb.properties.modified = FIXED_TIMESTAMP
    wb.save(OUTPUT_XLSX)
    make_deterministic(OUTPUT_XLSX)
    filled = sum(1 for row in rows if (row.get("minutes_per_occurrence") or "").strip())
    print(f"Wrote {OUTPUT_XLSX}: {len(rows)} rows, {filled} with illustrative values; {n_assumptions} rows on ASSUMPTIONS.")


if __name__ == "__main__":
    main()

