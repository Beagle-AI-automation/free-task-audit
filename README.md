# Task audit workbook (free, by Beagle AI)

## What this is

`task_audit_workbook.xlsx` is a free spreadsheet that ranks your own recurring admin tasks by annual hours and tells you which ones are worth automating first, which ones to standardize first, which to batch or template, and which to leave alone. You type in minutes and frequency for each task and judge one score, variability. The sheet does the rest. It takes about twenty five minutes.

It comes pre-filled with an illustrative example firm so you can see it working. Overwrite the example rows with your own tasks. Rows 62 to 81 are also ready to type into. From row 82 down there are no formulas, so a task typed there is not ranked.

Illustrative firm: 14 staff, typical of US plumbing/HVAC firms with 10-19 employees (avg 13.4, Census 2022). Minutes per task are our assumptions.

Everything is in hours. The only money-related cell is an optional rate in SETTINGS B4 that ships blank, and no chart reads it.

## Which application to open it in

Any of these, with no add-ins:

- Microsoft Excel 2016 or later, or Excel 365, on Windows or Mac
- Free Google Sheets in a web browser (use the Sheets link below)

The formulas use only IF, OR, AND, NOT, ISNUMBER, VLOOKUP, RANK, COUNTIF, SUMIF, SUM and ROUND, so they behave the same in both. A phone works for reading, but a laptop is much easier for filling it in.

## How to get your own file

Pick one:

- **Excel:** on this repo's GitHub page, click `task_audit_workbook.xlsx`, then the download button, and open the file. If Excel shows a yellow Protected View bar, click Enable Editing.
- **Google Sheets:** download the file as above, then in Google Sheets choose File, Import, Upload. Your imported file is yours and editable. Google Sheets does not import the quadrant chart, so use `chart_2_quadrant.png` or Excel for that one.
- **Whole repo, to rerun the numbers:** `git clone https://github.com/Beagle-AI-automation/free-task-audit.git`, then see Rerun every number below.

The sheets are protected with no password. That is guidance, not security: it stops you overwriting a formula by accident. If you ever need to change a locked cell, use Review, Unprotect Sheet in Excel (Data, Protect sheets and ranges in Google Sheets). No password is asked for.

## How to fill it in

1. Open the `START HERE` tab. It lists every cell you type (C, D, E, F, G, L and R) and the answers (J, M and N).
2. Go to the `TASK AUDIT` tab. Each row is one recurring task. White cells are yours to edit. Grey cells are formulas. Grey italic values are our illustrative example. Overwrite the example rows with your own tasks. Rows 62 to 81 are empty and already have the formulas. Rows from 82 down have no formulas, so do not type tasks there. To insert a row, unprotect first (no password) and copy a whole row, columns A to CK.
3. Delete the rows or whole function blocks that do not apply to you. The sheet is protected, and Excel and LibreOffice will not delete a row that holds locked formula cells while it is protected, so unprotect it first: Review, Unprotect Sheet in Excel (Data, Protect sheets and ranges in Google Sheets). No password is asked for. Then select the rows, right click, Delete, and protect the sheet again if you like. The formulas and all three charts survive a row delete: the chart data sits below the task rows (row 90 down, columns W to CK) and moves up with them.
4. For each task, fill in:
   - **C, Recurring task:** a verb and an object, such as "Chase an unpaid invoice by phone".
   - **D, Who does it:** pick a role from the dropdown. Edit the role list on `SETTINGS` (B12 to B20) to match your team.
   - **E, Minutes per occurrence:** your best estimate, as a whole number of minutes greater than 0. The sheet refuses a decimal such as 7.5, so round to the nearest minute.
   - **F and G, How many times, Per:** for example 5 per Week. Per is a dropdown: Day, Week, Month, Quarter, Year.
   - **L, Variability score 1 to 5:** the one score you judge yourself. The `HOW TO SCORE` tab has the three questions.
   - **R, Notes:** anything you like.
5. Columns H, I, J, K, M, N, O and P fill in by themselves: times per year, annual hours, a volume score, the quadrant, the rank and the share of hours. Column L does not. You type it.
6. Column Q is a locked formula, Your cost of time optional. Leave it alone. The rate you type, if you want one, goes in `SETTINGS` B4, which ships blank. Nothing in the ranking or the charts reads B4 or column Q, and the order does not change if you fill B4 in. We do not supply a rate.

A typed bad value is refused and the old value stays. A pasted bad score blanks only the quadrant. A pasted bad Per blanks H to P except L. Bad or blank minutes blank the hour columns. The rest of the sheet keeps working.

## What it tells you

- **Column J and the Pareto chart:** where your hours actually go, and how few tasks hold most of them.
- **Column M and the quadrant chart:** which of the four places each task sits: Automate first, Standardize first, Batch or template, or Leave alone.
- **The waterfall chart:** the hours recovered if you fix the top three tasks in Automate first, using recovery fractions on the `ASSUMPTIONS` tab that you can change.

Start with the top three in Automate first, not the top three by hours. For anything in Standardize first, write the rule down and run it by hand for two weeks before automating anything.

The charts sit on the `TASK AUDIT` tab, to the right of the data.

## Illustrative data label

Illustrative firm: 14 staff, typical of US plumbing/HVAC firms with 10-19 employees (avg 13.4, Census 2022). Minutes per task are our assumptions.

The sixty task names and the minutes and frequency behind them are illustrative inputs we chose and published for that example firm, not measurements of any real business.

Every value in the example, and why we chose it, is on the `ASSUMPTIONS` tab and in `assumptions.md`. The ranking method is what transfers to you, not any of our numbers. Nothing in the charts is a finding about real firms.

## Rerun every number

For anyone checking the numbers. You need Python 3.9 or newer, and LibreOffice (free) for the recalculation step.

```bash
pip install -r requirements.txt
bash run_all.sh
```

`run_all.sh` uses `python3` if that command exists, otherwise `python`. That covers Git Bash on Windows, where the command is `python`. To choose the interpreter yourself, set `PYTHON`, for example `PYTHON=python bash run_all.sh`.

The script rebuilds the workbook from `illustrative_values.csv` and `assumptions.md`, checks that the two files agree (`check_values.py`), and writes `WORKBOOK_NUMBERS.md` from the recalculated workbook (`read_numbers.py`).

If LibreOffice is not installed, `read_numbers.py` prints a warning and leaves `WORKBOOK_NUMBERS.md` as it is. It does not overwrite it.

Rerunning on unchanged inputs gives the same cell values. The `.xlsx` file itself can differ from the committed one between versions of Python and openpyxl, so git may show it as changed even when every value is the same.

The chart PNGs are drawn from the same workbook values. `chart_1_pareto.png` and `chart_2_quadrant.png` are saved by hand from the spreadsheet charts. `python3 chart_3_waterfall.py --png` (or `python chart_3_waterfall.py --png`) redraws `chart_3_waterfall.png` with matplotlib, which is in `requirements.txt`. The build itself needs only openpyxl.

## Spelling

The workbook labels use the spelling "Standardise first". It is the same quadrant this README calls standardize first.

## License

- Code (the `.py` and `.sh` files): MIT, see `LICENSE`.
- The workbook, its sheet text, the example data and the charts are free to use, change and share under CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Credit "Beagle AI".

Made by Beagle AI. More free tools: https://tools.beaglecorp.com
