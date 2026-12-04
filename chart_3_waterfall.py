"""Chart 3, chart_3_waterfall.png: hours recovered if the top three are fixed.

Spec: opening bar is total annual hours
across all tasks. Three descending bars are the hours recovered from the top
three tasks in the Automate first quadrant (read off column M, in rank order
from column N), not simply the top three by hours. Each step uses a recovery
fraction that sits visibly on the ASSUMPTIONS sheet, which the reader can
change. Closing bar is remaining hours.

Honesty requirement: the axis is hours, word for word. No money axis, no
secondary axis, no money annotation, and nothing about what the recovered
hours are worth. The chart never reads column Q or SETTINGS!B4, and the
title's second line carries the word Illustrative.

Nothing here invents a value. Every number on the chart is a formula on the
sheet, built from columns C, J, M and N and the three fraction cells on
ASSUMPTIONS. Formulas use only the allowed functions: IF, SUMIF, SUM, VLOOKUP,
COUNTIF, ROUND.

How it is built, so it behaves the same in Excel and Google Sheets: a stacked
column chart. The first series is an invisible base that lifts each step to
the right height; the second series is the visible bar. Spreadsheet waterfall
chart types differ between applications, so a stacked column is the portable
version.

How the k-th Automate first task is found without SMALL or COUNTIFS: helper
column CA is 1 for an Automate first row and 0 otherwise. Column CB is that
row's position among Automate first rows in rank order, a SUMIF of CA over
every row whose rank is at or below this one. VLOOKUP(k, CB:CD) then reads the
task name and hours. A mid-sheet row delete keeps every range intact.

How it is used: build_workbook.py calls add_recovery_fractions() on the
ASSUMPTIONS sheet and add_chart_3(ws) on TASK AUDIT before wb.save(), next to
add_chart_1 and add_chart_2, because openpyxl drops charts in a file it reopens.

Getting the PNG. The native chart is in the workbook, and the reader gets it
working. The committed chart_3_waterfall.png is drawn from the same cells:
run `python3 chart_3_waterfall.py --png`. It recalculates a temporary copy of
the workbook with LibreOffice (the same route read_numbers.py uses), reads the
waterfall helper cells, and draws them with matplotlib at 2x. matplotlib is
imported only for that optional export, so the build itself still needs
openpyxl alone.
"""
import re
import sys

from openpyxl.chart import BarChart, Reference
from openpyxl.chart.label import DataLabelList
from openpyxl.styles import Alignment, Font

WORKBOOK_XLSX = "task_audit_workbook.xlsx"
ASSUMPTIONS_MD = "assumptions.md"
OUTPUT_PNG = "chart_3_waterfall.png"
SHEET = "TASK AUDIT"
ASSUMPTIONS_SHEET = "ASSUMPTIONS"

from chart_1_pareto import FIRST, LAST  # noqa: E402
CHART_ANCHOR = "AC66"   # below chart 2 (AC32)
CHART_TITLE = ("Hours recovered if the top three Automate first tasks are fixed\n"
               "Illustrative example firm: annual hours, recovery fractions on ASSUMPTIONS")
AXIS_TITLE = "Annual hours"

# The recovery fraction block on the ASSUMPTIONS sheet, below the 60 task rows.
FRACTION_TITLE_ROW = 66
FRACTION_HEADER_ROW = 67
FRACTION_ROWS = (68, 69, 70)
FRACTION_STEP_COL, FRACTION_VALUE_COL, FRACTION_STATUS_COL, FRACTION_WHY_COL = "B", "C", "D", "I"
FRACTION_CELLS = [f"{ASSUMPTIONS_SHEET}!${FRACTION_VALUE_COL}${r}" for r in FRACTION_ROWS]

# Helper block on TASK AUDIT, to the right of chart 2's helpers (BA to BT).
# Per-row helpers (CA to CD) sit on the task rows. The five waterfall bars sit
# below the task rows from HELPER_TOP (shared with charts 1 and 2), so deleting
# any task row only shifts them; a test run found that deleting one of rows
# 2 to 6 used to delete a waterfall step.
from chart_1_pareto import HELPER_TOP  # noqa: E402, F811

IS_AUTO, AUTO_ORDER, AUTO_TASK, AUTO_HOURS = "CA", "CB", "CC", "CD"
STEP_LABEL, STEP_BASE, STEP_BAR, STEP_FRACTION, STEP_TASK, STEP_HOURS = "CF", "CG", "CH", "CI", "CJ", "CK"
WF_FIRST, WF_LAST = HELPER_TOP + 1, HELPER_TOP + 5   # five bars: total, three steps, remaining
REMAINING_CELL = f"{STEP_BAR}{WF_LAST}"
TOTAL_CELL = f"{STEP_BAR}{WF_FIRST}"
RECOVERED_CELL = f"{STEP_BAR}{WF_LAST + 2}"   # the three steps added up, not charted

OPEN_COLOUR = "4D4D4D"
STEP_COLOUR = "1B9E77"             # Automate first, the same colour as chart 2 and column M
CLOSE_COLOUR = "9E9E9E"


def read_fractions(path=ASSUMPTIONS_MD):
    """Read the Recovery fractions table of assumptions.md.

    Returns a list of (step, value or None, why, status). A value that is not a
    number (for example [FIGURE NEEDED]) is returned as None and written blank,
    so nothing is invented."""
    rows, in_section = [], False
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            if line.startswith("## "):
                in_section = line.strip() == "## Recovery fractions"
                continue
            if not in_section or not line.strip().startswith("|"):
                continue
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if len(cells) < 4 or not re.search(r"recovery fraction", cells[0], re.I):
                continue
            try:
                value = float(cells[1])
            except ValueError:
                value = None
            rows.append((cells[0], value, cells[2], cells[3]))
    return rows


def add_recovery_fractions(ws, path=ASSUMPTIONS_MD):
    """Write the three recovery fractions onto the ASSUMPTIONS sheet."""
    rows = read_fractions(path)
    if len(rows) != len(FRACTION_ROWS):
        raise SystemExit(f"assumptions.md: expected 3 recovery fraction rows, found {len(rows)}")
    ws[f"A{FRACTION_TITLE_ROW}"] = (
        "Recovery fractions. Illustrative and conservative. Each is a fraction of the hours in one "
        "task: the first, second and third task in the Automate first quadrant, in rank order. "
        "Chart 3 reads column C. Change them to your own (the sheet has no password).")
    ws[f"A{FRACTION_TITLE_ROW}"].font = Font(bold=True)
    for col, name in zip((FRACTION_STEP_COL, FRACTION_VALUE_COL, FRACTION_STATUS_COL, FRACTION_WHY_COL),
                         ("Step", "Set to", "Status", "Why this figure")):
        ws[f"{col}{FRACTION_HEADER_ROW}"] = name
        ws[f"{col}{FRACTION_HEADER_ROW}"].font = Font(bold=True)
    for r, (step, value, why, status) in zip(FRACTION_ROWS, rows):
        ws[f"{FRACTION_STEP_COL}{r}"] = step
        ws[f"{FRACTION_VALUE_COL}{r}"] = value
        ws[f"{FRACTION_VALUE_COL}{r}"].number_format = "0%"
        ws[f"{FRACTION_STATUS_COL}{r}"] = status
        ws[f"{FRACTION_WHY_COL}{r}"] = why
        for col in (FRACTION_STATUS_COL, FRACTION_WHY_COL):
            ws[f"{col}{r}"].alignment = Alignment(wrap_text=True, vertical="top")
    return rows


def add_helper_formulas(ws):
    ws[f"{IS_AUTO}1"], ws[f"{AUTO_ORDER}1"] = "Chart 3: Automate first", "Chart 3: order in quadrant"
    ws[f"{AUTO_TASK}1"], ws[f"{AUTO_HOURS}1"] = "Chart 3: task", "Chart 3: annual hours"
    ranks = f"$N${FIRST}:$N${LAST}"
    for r in range(FIRST, LAST + 1):
        ws[f"{IS_AUTO}{r}"] = f'=IF($M{r}="Automate first",1,0)'
        ws[f"{AUTO_ORDER}{r}"] = (
            f'=IF(${IS_AUTO}{r}=1,SUMIF({ranks},"<="&$N{r},${IS_AUTO}${FIRST}:${IS_AUTO}${LAST}),"")')
        ws[f"{AUTO_TASK}{r}"] = f"=$C{r}"
        ws[f"{AUTO_HOURS}{r}"] = f"=$J{r}"

    for col, name in ((STEP_LABEL, "Waterfall bar"), (STEP_BASE, "Invisible base"),
                      (STEP_BAR, "Hours"), (STEP_FRACTION, "Recovery fraction"),
                      (STEP_TASK, "Task"), (STEP_HOURS, "Task annual hours")):
        ws[f"{col}{HELPER_TOP}"] = name
    lookup = f"${AUTO_ORDER}${FIRST}:${AUTO_HOURS}${LAST}"
    total = f"SUM($J${FIRST}:$J${LAST})"

    ws[f"{STEP_LABEL}{WF_FIRST}"] = "Total annual hours"
    ws[f"{STEP_BASE}{WF_FIRST}"] = 0
    ws[f"{STEP_BAR}{WF_FIRST}"] = f'=IF({total}=0,"",ROUND({total},1))'
    for k, fraction_cell in enumerate(FRACTION_CELLS, start=1):
        r = WF_FIRST + k
        missing = f"COUNTIF(${AUTO_ORDER}${FIRST}:${AUTO_ORDER}${LAST},{k})=0"
        ws[f"{STEP_FRACTION}{r}"] = f'=IF({fraction_cell}="","",{fraction_cell})'
        ws[f"{STEP_FRACTION}{r}"].number_format = "0%"
        ws[f"{STEP_TASK}{r}"] = f'=IF({missing},"",VLOOKUP({k},{lookup},2,FALSE))'
        ws[f"{STEP_HOURS}{r}"] = f'=IF({missing},"",VLOOKUP({k},{lookup},3,FALSE))'
        ws[f"{STEP_LABEL}{r}"] = f'=IF({STEP_TASK}{r}="","Step {k}","Recovered: "&{STEP_TASK}{r})'
        ws[f"{STEP_BAR}{r}"] = (
            f'=IF(OR({STEP_HOURS}{r}="",{STEP_FRACTION}{r}=""),"",ROUND({STEP_HOURS}{r}*{STEP_FRACTION}{r},1))')
        previous = " - ".join([f"{STEP_BAR}{WF_FIRST}"] + [f"SUM({STEP_BAR}{WF_FIRST + 1}:{STEP_BAR}{r})"])
        ws[f"{STEP_BASE}{r}"] = f'=IF(OR({STEP_BAR}{WF_FIRST}="",{STEP_BAR}{r}=""),0,{previous})'
    ws[f"{STEP_LABEL}{WF_LAST}"] = "Remaining hours"
    ws[f"{STEP_BASE}{WF_LAST}"] = 0
    steps = f"{STEP_BAR}{WF_FIRST + 1}:{STEP_BAR}{WF_LAST - 1}"
    ws[REMAINING_CELL] = (f'=IF(OR({TOTAL_CELL}="",COUNTIF({steps},">=0")<3),"",'
                          f'ROUND({TOTAL_CELL}-SUM({steps}),1))')
    ws[f"{STEP_LABEL}{WF_LAST + 2}"] = "Hours recovered by the three steps"
    ws[RECOVERED_CELL] = f'=IF({REMAINING_CELL}="","",ROUND(SUM({steps}),1))'


def build_chart(ws):
    chart = BarChart()
    chart.type = "col"
    chart.grouping = "stacked"
    chart.overlap = 100
    chart.gapWidth = 60
    cats = Reference(ws, range_string=f"'{SHEET}'!${STEP_LABEL}${WF_FIRST}:${STEP_LABEL}${WF_LAST}")
    chart.add_data(Reference(ws, range_string=f"'{SHEET}'!${STEP_BASE}${HELPER_TOP}:${STEP_BASE}${WF_LAST}"),
                   titles_from_data=True)
    chart.add_data(Reference(ws, range_string=f"'{SHEET}'!${STEP_BAR}${HELPER_TOP}:${STEP_BAR}${WF_LAST}"),
                   titles_from_data=True)
    chart.set_categories(cats)
    base, bars = chart.series
    base.graphicalProperties.noFill = True
    base.graphicalProperties.line.noFill = True
    bars.graphicalProperties.solidFill = STEP_COLOUR
    bars.dLbls = DataLabelList(showVal=True, showSerName=False, showCatName=False,
                               showLegendKey=False)
    chart.y_axis.title = AXIS_TITLE
    chart.y_axis.scaling.min = 0
    chart.y_axis.delete = False
    chart.x_axis.delete = False
    chart.title = CHART_TITLE
    chart.legend = None
    chart.width, chart.height = 26, 14
    ws.add_chart(chart, CHART_ANCHOR)
    return chart


def add_chart_3(ws):
    add_helper_formulas(ws)
    return build_chart(ws)


def read_waterfall():
    """Recalculate a temporary copy of the workbook and read the waterfall cells."""
    from openpyxl import load_workbook

    from read_numbers import recalculated_copy
    source, how = recalculated_copy(WORKBOOK_XLSX)
    if not source:
        raise SystemExit(f"Cannot read results: {how}. Nothing drawn and no value invented.")
    ws = load_workbook(source, data_only=True)[SHEET]
    bars = []
    for r in range(WF_FIRST, WF_LAST + 1):
        bars.append({
            "label": ws[f"{STEP_LABEL}{r}"].value,
            "base": ws[f"{STEP_BASE}{r}"].value,
            "hours": ws[f"{STEP_BAR}{r}"].value,
            "fraction": ws[f"{STEP_FRACTION}{r}"].value,
            "task": ws[f"{STEP_TASK}{r}"].value,
            "task_hours": ws[f"{STEP_HOURS}{r}"].value,
        })
    recovered = ws[RECOVERED_CELL].value
    missing = [b["label"] for b in bars if not isinstance(b["hours"], (int, float))]
    if missing:
        raise SystemExit(f"CHART 3 WAITING: no hours for {missing}. Nothing drawn and no value invented.")
    if not isinstance(recovered, (int, float)):
        raise SystemExit("CHART 3 WAITING: no total for the three steps. Nothing drawn.")
    return bars, recovered, how


def draw_png(bars, recovered, path=OUTPUT_PNG):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    labels, colours = [], []
    for i, b in enumerate(bars):
        if i == 0:
            labels.append("Total annual hours\n(all 60 tasks)")
            colours.append("#" + OPEN_COLOUR)
        elif i == len(bars) - 1:
            labels.append("Remaining hours")
            colours.append("#" + CLOSE_COLOUR)
        else:
            labels.append(f"{b['task']}\n{b['fraction']:.0%} of {b['task_hours']:g} hours")
            colours.append("#" + STEP_COLOUR)

    fig, ax = plt.subplots(figsize=(12, 7.2), dpi=200)
    x = range(len(bars))
    ax.bar(x, [b["hours"] for b in bars], bottom=[b["base"] for b in bars], color=colours, width=0.6)
    for i, b in enumerate(bars):
        top = b["base"] + b["hours"]
        text = f"{b['hours']:,.1f}".rstrip("0").rstrip(".")
        ax.text(i, top + 60, ("-" if 0 < i < len(bars) - 1 else "") + text,
                ha="center", va="bottom", fontsize=11, fontweight="bold")
        if i < len(bars) - 1:
            level = b["base"] if 0 < i else b["hours"]
            ax.plot([i + 0.3, i + 0.7], [level, level], color="#999999", lw=0.8, ls=":")
    ax.text(2, bars[0]["hours"] * 0.55,
            f"The three steps together: {recovered:,.1f} hours a year".replace(".0 ", " "),
            ha="center", va="center", fontsize=12,
            bbox=dict(boxstyle="round,pad=0.5", fc="white", ec="#1B9E77"))
    ax.set_xticks(list(x))
    ax.set_xticklabels(labels, fontsize=10)
    ax.set_ylabel(AXIS_TITLE, fontsize=12)
    ax.set_ylim(0, bars[0]["hours"] * 1.12)
    ax.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v, _: f"{v:,.0f}"))
    ax.grid(axis="y", color="#eeeeee")
    ax.set_axisbelow(True)
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    fig.suptitle("Hours recovered if the top three Automate first tasks are fixed",
                 fontsize=16, fontweight="bold", y=0.97)
    ax.set_title("Illustrative data: the top three tasks in the Automate first quadrant, not the top three "
                 "by hours.\nRecovery fractions are conservative inputs on the ASSUMPTIONS sheet.",
                 fontsize=10.5, color="#555555", style="italic", pad=14)
    fig.tight_layout(rect=(0, 0, 1, 0.95))
    fig.savefig(path, dpi=200)
    plt.close(fig)


def main(argv):
    if "--png" not in argv:
        print("Chart 3 is built into the workbook by build_workbook.py. "
              "Run `python3 chart_3_waterfall.py --png` to redraw chart_3_waterfall.png from it.")
        return 0
    bars, recovered, how = read_waterfall()
    draw_png(bars, recovered)
    print(f"Wrote {OUTPUT_PNG} from the workbook ({how}): "
          + "; ".join(f"{b['label']} {b['hours']}" for b in bars))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
