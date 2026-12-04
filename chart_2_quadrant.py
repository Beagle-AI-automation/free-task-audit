"""Chart 2, chart_2_quadrant.png: volume against variability.

Spec: a native spreadsheet chart on the
TASK AUDIT sheet. X axis is volume score (column K), Y axis is variability
score (column L), bubble size is annual hours (column J), gridlines at 3.5 on
both axes dividing four quadrants. The four labels sit in the chart corners,
exactly: Automate first (high volume, low variability), Standardise first
(high volume, high variability), Batch or template (low volume, low
variability), Leave alone (low volume, high variability). Only the top five
tasks by hours (column N) are labelled.

Nothing here invents a value. Every point on the chart is a formula on the
sheet, built from columns C, J, K, L, M and N. The chart never reads column Q
or SETTINGS!B4, and the title's second line carries the word Illustrative.

How it is built, so it behaves the same in Excel and Google Sheets:

* One bubble series per quadrant, coloured with QUADRANT_COLOURS (the same
  four colours as the column M conditional formatting). Each series shares the
  X and Y helper columns; its size column holds annual hours only for rows in
  that quadrant and 0 for every other row, so a bubble shows once, in its own
  colour. Blank rows plot at 0,0 with size 0, outside the 0.5 to 5.5 axes, so
  no helper cell is ever text (text in an X range makes Excel renumber X).
* The axes cross at 3.5, which draws the two quadrant dividers. Tick labels
  are off (with the axes running 0.5 to 5.5 they would read 0.5, 1.5 ...),
  so the axis titles carry the scale.
* The corner labels are four one-point series at the corners with a data label
  showing the series name. The top five labels are five one-point series whose
  name is a formula reading the task name for rank 1 to 5 off column N.
* Formulas use only the allowed functions: IF, COUNTIF, SUMIF, VLOOKUP.

How it is used: build_workbook.py calls add_chart_2(ws) before wb.save(), next
to add_chart_1, because openpyxl drops charts in a file it reopens.

Getting the PNG (by hand, because the chart is native, same route as chart 1):
open the committed workbook in Excel, let it calculate, check the corners and
the top five labels, then right-click the chart, Save as Picture, and save a
PNG at twice the on-screen size as chart_2_quadrant.png in the repo root. In
free Google Sheets: chart menu, Download, PNG image.
"""
import csv
import sys

from openpyxl import load_workbook
from openpyxl.chart import BubbleChart, Reference, Series
from openpyxl.chart.data_source import NumDataSource, NumRef, StrRef
from openpyxl.chart.label import DataLabelList
from openpyxl.chart.series import SeriesLabel

VALUES_CSV = "illustrative_values.csv"
WORKBOOK_XLSX = "task_audit_workbook.xlsx"
SHEET = "TASK AUDIT"

from chart_1_pareto import FIRST, LAST  # noqa: E402
TOP_N = 5
DIVIDER = 3.5
AXIS_MIN, AXIS_MAX = 0.5, 5.5
CHART_ANCHOR = "AC32"   # below chart 1 (AC2)
CHART_TITLE = "Volume against variability\nIllustrative example firm: bubble size is annual hours"

QUADRANT_COLOURS = {    # one source of truth for chart 2 and column M fills
    "Automate first": "1B9E77",
    "Standardise first": "D95F02",
    "Batch or template": "7570B3",
    "Leave alone": "666666",
}
CORNERS = {             # label: (x, y, label position)
    "Automate first": (5.3, 0.7, "l"),
    "Standardise first": (5.3, 5.3, "l"),
    "Batch or template": (0.7, 0.7, "r"),
    "Leave alone": (0.7, 5.3, "r"),
}

# Helper block, well to the right of chart 1's helpers (T to AA) and chart.
# Per-row helpers sit on the task rows; the fixed top 5 and corner blocks sit
# below the task rows from HELPER_TOP (shared with chart 1), so deleting any
# task row only shifts them and never removes a label.
from chart_1_pareto import HELPER_TOP  # noqa: E402, F811

X_COL, Y_COL = "BA", "BB"
SIZE_COLS = dict(zip(QUADRANT_COLOURS, ["BC", "BD", "BE", "BF"]))
KEY_COL, NAME_COL = "BH", "BI"                 # rank key and task name per row
TOP_RANK, TOP_NAME, TOP_X, TOP_Y, TOP_S = "BK", "BL", "BM", "BN", "BO"
CORNER_NAME, CORNER_X, CORNER_Y, CORNER_S = "BQ", "BR", "BS", "BT"
TINY = 0.001                                   # size for label-only points
TOP_LABEL_POSITIONS = ["t", "b", "r", "l", "t"]  # alternate so labels on one spot collide less


def add_helper_formulas(ws):
    ws[f"{X_COL}1"], ws[f"{Y_COL}1"] = "Chart 2 x: volume", "Chart 2 y: variability"
    ws[f"{KEY_COL}1"], ws[f"{NAME_COL}1"] = "Chart 2 key: rank", "Chart 2 key: task"
    for label, col in SIZE_COLS.items():
        ws[f"{col}1"] = f"Chart 2 size: {label}"
    for r in range(FIRST, LAST + 1):
        ws[f"{X_COL}{r}"] = f'=IF($M{r}="",0,$K{r})'
        ws[f"{Y_COL}{r}"] = f'=IF($M{r}="",0,$L{r})'
        for label, col in SIZE_COLS.items():
            ws[f"{col}{r}"] = f'=IF($M{r}="{label}",$J{r},0)'
        ws[f"{KEY_COL}{r}"] = f'=IF($N{r}="","",$N{r})'
        ws[f"{NAME_COL}{r}"] = f"=$C{r}"

    ranks = f"$N${FIRST}:$N${LAST}"
    h = HELPER_TOP
    ws[f"{TOP_RANK}{h}"], ws[f"{TOP_NAME}{h}"] = "Top 5 rank", "Top 5 task"
    ws[f"{TOP_X}{h}"], ws[f"{TOP_Y}{h}"], ws[f"{TOP_S}{h}"] = "x", "y", "size"
    for k in range(1, TOP_N + 1):
        r = h + k
        missing = f"COUNTIF({ranks},${TOP_RANK}{r})=0"
        ws[f"{TOP_RANK}{r}"] = k
        ws[f"{TOP_NAME}{r}"] = (
            f'=IF({missing},"",VLOOKUP(${TOP_RANK}{r},${KEY_COL}${FIRST}:${NAME_COL}${LAST},2,FALSE))'
        )
        ws[f"{TOP_X}{r}"] = f'=IF({missing},0,SUMIF({ranks},${TOP_RANK}{r},${X_COL}${FIRST}:${X_COL}${LAST}))'
        ws[f"{TOP_Y}{r}"] = f'=IF({missing},0,SUMIF({ranks},${TOP_RANK}{r},${Y_COL}${FIRST}:${Y_COL}${LAST}))'
        ws[f"{TOP_S}{r}"] = TINY

    ws[f"{CORNER_NAME}{h}"], ws[f"{CORNER_X}{h}"], ws[f"{CORNER_Y}{h}"], ws[f"{CORNER_S}{h}"] = (
        "Corner label", "x", "y", "size")
    for i, (label, (x, y, _)) in enumerate(CORNERS.items()):
        r = h + 1 + i
        ws[f"{CORNER_NAME}{r}"], ws[f"{CORNER_X}{r}"], ws[f"{CORNER_Y}{r}"] = label, x, y
        ws[f"{CORNER_S}{r}"] = TINY


def _ref(ws, col, r1, r2):
    return Reference(ws, range_string=f"'{SHEET}'!${col}${r1}:${col}${r2}")


def _labelled_point(ws, xcol, ycol, scol, r, name_ref=None, name=None, pos="r", bold=False):
    s = Series(values=_ref(ws, ycol, r, r), xvalues=_ref(ws, xcol, r, r),
               zvalues=_ref(ws, scol, r, r))
    s.tx = SeriesLabel(strRef=StrRef(name_ref)) if name_ref else SeriesLabel(v=name)
    s.graphicalProperties.noFill = True
    s.graphicalProperties.line.noFill = True
    s.dLbls = DataLabelList(showSerName=True, showVal=False, showCatName=False,
                            showLegendKey=False, showBubbleSize=False, dLblPos=pos)
    return s


def build_chart(ws):
    chart = BubbleChart()
    chart.style = 18
    chart.title = CHART_TITLE
    chart.legend = None
    for label, hexc in QUADRANT_COLOURS.items():
        s = Series(values=_ref(ws, Y_COL, FIRST, LAST), xvalues=_ref(ws, X_COL, FIRST, LAST),
                   zvalues=_ref(ws, SIZE_COLS[label], FIRST, LAST), title=label)
        s.graphicalProperties.solidFill = hexc
        s.graphicalProperties.line.noFill = True  # no outline, so zero-size bubbles leave no ring
        chart.series.append(s)
    for k in range(1, TOP_N + 1):
        r = HELPER_TOP + k
        chart.series.append(_labelled_point(
            ws, TOP_X, TOP_Y, TOP_S, r, name_ref=f"'{SHEET}'!${TOP_NAME}${r}",
            pos=TOP_LABEL_POSITIONS[k - 1]))
    for i, (label, (_, _, pos)) in enumerate(CORNERS.items()):
        chart.series.append(_labelled_point(ws, CORNER_X, CORNER_Y, CORNER_S, HELPER_TOP + 1 + i,
                                            name=label, pos=pos))
    for axis, title in ((chart.x_axis, "Volume score, 1 at the left to 5 at the right (column K)"),
                        (chart.y_axis, "Variability score, 1 at the bottom to 5 at the top (column L)")):
        axis.title = title
        axis.scaling.min, axis.scaling.max = AXIS_MIN, AXIS_MAX
        axis.majorUnit = 1
        axis.majorGridlines = None
        axis.crossesAt = DIVIDER          # the quadrant dividers
        axis.delete = False
        axis.tickLblPos = "none"          # ticks would read 0.5, 1.5 ...; the titles carry the scale
    chart.bubbleScale = 60
    chart.width, chart.height = 22, 16
    ws.add_chart(chart, CHART_ANCHOR)
    return chart


def add_chart_2(ws):
    add_helper_formulas(ws)
    return build_chart(ws)


def inputs_ready():
    with open(VALUES_CSV, newline="", encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    filled = [r for r in rows if all(r[f].strip() for f in
              ("minutes_per_occurrence", "how_many_times", "per", "variability_score"))]
    if not filled:
        return False, "no minutes, frequency and variability values in illustrative_values.csv yet"
    return True, f"{len(filled)} of {len(rows)} rows have minutes, frequency and variability"


def main():
    ready, reason = inputs_ready()
    if not ready:
        print(f"CHART 2 WAITING: {reason}. The native chart is built into the workbook by "
              "build_workbook.py; export chart_2_quadrant.png by hand once values exist.")
        return 0
    print(f"CHART 2 READY ({reason}). Open task_audit_workbook.xlsx, check the chart, export the PNG at 2x.")
    return 0


if __name__ == "__main__":
    sys.exit(main())


