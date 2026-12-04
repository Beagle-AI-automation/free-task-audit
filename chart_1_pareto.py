"""Chart 1, chart_1_pareto.png: the hours are concentrated.

Spec: a native spreadsheet chart on the
TASK AUDIT sheet. Bars are annual hours per task (column J) sorted descending,
top 20 tasks shown. A line on a secondary axis is cumulative share (column P).
A horizontal reference line at 80%, with a callout reading off where the line
crosses it: "N tasks hold 80% of the hours in the data on this sheet
(illustrative example until you add your own)." An earlier wording, "in this
illustrative firm", became wrong once a reader typed in their own tasks.
N is read off column P by a formula and is never typed.

Nothing here invents a value. Every number on the chart is a formula on the
sheet, built from columns C, J, N, O and P. The chart never reads column Q or
SETTINGS!B4, and the chart carries the word Illustrative in its subtitle
(the second line of the title). The callout is the legend label of the 80%
reference line, taken from a formula cell, so it updates with the values.

Formulas use only the allowed functions: IF, COUNTIF, SUMIF, SUM, VLOOKUP.

How it is used:

* add_chart_1(ws) adds the helper block and the native chart to the TASK AUDIT
  sheet. The best place to call it is build_workbook.py, just before
  wb.save(), once the H to Q formulas exist:
      from chart_1_pareto import add_chart_1
      add_chart_1(sheets["TASK AUDIT"])
* Run as a script, it first checks that the inputs exist. With no minutes or
  frequency in illustrative_values.csv, or no formulas in column J yet, it
  prints CHART 1 WAITING, draws nothing and exits 0. When the inputs exist it
  adds the chart to task_audit_workbook.xlsx. Note that openpyxl drops charts
  that are already in a file it reopens, so once chart 2 or chart 3 is in the
  workbook, use the build_workbook.py route above.

Getting the PNG (by hand, because the chart is native): open the committed
workbook in Excel, let it calculate, check the callout and the 80% line, then
right-click the chart, choose Save as Picture and save a PNG at twice the
on-screen size. In free Google Sheets: chart menu, Download, PNG image.
Save as chart_1_pareto.png in the repo root.
"""
import csv
import sys

from openpyxl import load_workbook
from openpyxl.chart import BarChart, LineChart, Reference
from openpyxl.chart.data_source import StrRef
from openpyxl.chart.series import SeriesLabel
from openpyxl.chart.series_factory import SeriesFactory as Series

VALUES_CSV = "illustrative_values.csv"
WORKBOOK_XLSX = "task_audit_workbook.xlsx"
SHEET = "TASK AUDIT"

FIRST, LAST = 2, 81
TOP_N = 20
REFERENCE_SHARE = 0.8
CHART_ANCHOR = "AC2"

# Per-row helpers sit to the right of the data (data ends at column R; S is a
# gap) on the task rows themselves, so a deleted task row takes only its own
# helpers with it. The fixed top 20 block sits BELOW the task rows, from
# HELPER_TOP, so deleting any of rows 2 to 81 only shifts it up and never
# deletes a rank (a test run found that deleting row 3 used to drop rank 2).
# Rows 62 to 81 are blank task rows, so the block starts at row 90, not 70.
HELPER_TOP = 90                             # header row of every fixed helper block
KEY_COL, NAME_COL = "T", "U"                # per-row rank key and task name
RANK, TASK, HOURS, CUMULATIVE, LINE80 = "W", "X", "Y", "Z", "AA"
COUNT_ROW = HELPER_TOP + TOP_N + 2
COUNT_CELL = f"X{COUNT_ROW}"                # N, read off column P
CALLOUT_CELL = f"X{COUNT_ROW + 1}"          # callout sentence
CALLOUT_TEXT = " tasks hold 80% of the hours in the data on this sheet (illustrative example until you add your own)."
CHART_TITLE = "The hours are concentrated\nIllustrative example firm: top 20 tasks by annual hours"


def add_helper_formulas(ws):
    ws[f"{KEY_COL}1"] = "Chart 1 key: rank"
    ws[f"{NAME_COL}1"] = "Chart 1 key: task"
    for r in range(FIRST, LAST + 1):
        ws[f"{KEY_COL}{r}"] = f'=IF($N{r}="","",$N{r})'
        ws[f"{NAME_COL}{r}"] = f"=$C{r}"

    h = HELPER_TOP
    ws[f"{RANK}{h}"] = "Rank"
    ws[f"{TASK}{h}"] = "Task"
    ws[f"{HOURS}{h}"] = "Annual hours"
    ws[f"{CUMULATIVE}{h}"] = "Cumulative share"
    ws[f"{LINE80}{h}"] = "80% reference"
    ranks = f"$N${FIRST}:$N${LAST}"
    for k in range(1, TOP_N + 1):
        r = HELPER_TOP + k
        missing = f"COUNTIF({ranks},${RANK}{r})=0"
        ws[f"{RANK}{r}"] = k
        ws[f"{TASK}{r}"] = (
            f'=IF({missing},"",VLOOKUP(${RANK}{r},${KEY_COL}${FIRST}:${NAME_COL}${LAST},2,FALSE))'
        )
        ws[f"{HOURS}{r}"] = f'=IF({missing},"",SUMIF({ranks},${RANK}{r},$J${FIRST}:$J${LAST}))'
        ws[f"{CUMULATIVE}{r}"] = (
            f'=IF({missing},"",SUMIF({ranks},"<="&${RANK}{r},$O${FIRST}:$O${LAST}))'
        )
        ws[f"{LINE80}{r}"] = f'=IF({missing},"",{REFERENCE_SHARE})'
        ws[f"{CUMULATIVE}{r}"].number_format = "0%"
        ws[f"{LINE80}{r}"].number_format = "0%"

    ws[f"{RANK}{COUNT_ROW}"] = "Tasks holding 80% of the hours (read off column P)"
    ws[COUNT_CELL] = (
        f'=IF(SUM($J${FIRST}:$J${LAST})=0,"",'
        f'COUNTIF($P${FIRST}:$P${LAST},"<{REFERENCE_SHARE}")+1)'
    )
    ws[f"{RANK}{COUNT_ROW + 1}"] = "Callout"
    ws[CALLOUT_CELL] = (
        f'=IF({COUNT_CELL}="","",{COUNT_CELL}&"{CALLOUT_TEXT}")'
    )


def build_chart(ws):
    h, rows = HELPER_TOP, HELPER_TOP + TOP_N
    bars = BarChart()
    bars.type = "col"
    bars.y_axis.title = "Annual hours"
    bars.add_data(Reference(ws, range_string=f"'{SHEET}'!${HOURS}${h}:${HOURS}${rows}"), titles_from_data=True)
    bars.set_categories(Reference(ws, range_string=f"'{SHEET}'!${TASK}${h + 1}:${TASK}${rows}"))

    line = LineChart()
    line.add_data(Reference(ws, range_string=f"'{SHEET}'!${CUMULATIVE}${h}:${CUMULATIVE}${rows}"),
                  titles_from_data=True)
    # The 80% reference line. Its legend label is the callout cell, so the
    # chart shows "N tasks hold 80% of the hours in the data on this sheet ..."
    # with N read off column P.
    reference = Series(Reference(ws, range_string=f"'{SHEET}'!${LINE80}${h + 1}:${LINE80}${rows}"))
    reference.tx = SeriesLabel(strRef=StrRef(f"'{SHEET}'!$X${COUNT_ROW + 1}"))
    line.series.append(reference)
    line.y_axis.axId = 200
    line.y_axis.title = "Cumulative share of hours"
    line.y_axis.number_format = "0%"
    line.y_axis.scaling.min = 0
    line.y_axis.scaling.max = 1
    line.y_axis.crosses = "max"
    line.series[1].graphicalProperties.line.dashStyle = "dash"

    bars += line
    bars.title = CHART_TITLE
    bars.legend.position = "b"
    bars.width, bars.height = 32, 14
    ws.add_chart(bars, CHART_ANCHOR)
    return bars


def add_chart_1(ws):
    add_helper_formulas(ws)
    return build_chart(ws)


def inputs_ready():
    with open(VALUES_CSV, newline="", encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    filled = [
        r for r in rows
        if r["minutes_per_occurrence"].strip() and r["how_many_times"].strip() and r["per"].strip()
    ]
    if not filled:
        return False, "no minutes, how many times or per values in illustrative_values.csv yet"
    wb = load_workbook(WORKBOOK_XLSX)
    j2 = wb[SHEET]["J2"].value
    if not (isinstance(j2, str) and j2.startswith("=")):
        return False, "column J has no annual hours formula yet (build_workbook.py formulas)"
    return True, f"{len(filled)} of {len(rows)} rows have minutes and frequency"


def main():
    ready, reason = inputs_ready()
    if not ready:
        print(f"CHART 1 WAITING: {reason}. Nothing drawn and no value invented.")
        return 0
    wb = load_workbook(WORKBOOK_XLSX)
    add_chart_1(wb[SHEET])
    wb.save(WORKBOOK_XLSX)
    print(f"Chart 1 added to {WORKBOOK_XLSX} ({reason}). Open it, check it, then export the PNG by hand.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
