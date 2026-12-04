# Taxonomy, final: 60 recurring tasks

**Illustrative.** These task names are inputs Beagle AI chose for an example 14 person home services firm (one office manager, two schedulers, one estimator, eight field technicians, two owners). They are not measurements of any real business, and nothing here is something an analysis found. Everything in this project stays in hours.

Final list. The `recurring_task` column of `illustrative_values.csv` holds exactly these 60 names. The *who* and *S/V* columns below are only suggestions; the published values are in `illustrative_values.csv`. S means the same steps every time, likely a low score. V means it varies, with judgement calls and exceptions, likely a high score.

|id|function|recurring_task|who (suggestion)|S/V|
|---|---|---|---|---|
|T01|Phones and intake|Triage inbound service calls|Office manager / schedulers|V|
|T02|Phones and intake|Return missed-call voicemails|Schedulers|S|
|T03|Phones and intake|Log new customer details|Schedulers|S|
|T04|Phones and intake|Screen after-hours emergency calls|Owners (on-call)|V|
|T05|Phones and intake|Answer website enquiry forms|Office manager|S|
|T06|Scheduling and dispatch|Book jobs into the calendar|Schedulers|S|
|T07|Scheduling and dispatch|Confirm next-day appointments|Schedulers|S|
|T08|Scheduling and dispatch|Reshuffle routes after cancellations|Schedulers|V|
|T09|Scheduling and dispatch|Dispatch urgent jobs to technicians|Schedulers|V|
|T10|Scheduling and dispatch|Balance technician weekly workloads|Schedulers|V|
|T11|Quoting and estimates|Draft written quotes from notes|Estimator|S|
|T12|Quoting and estimates|Scope non-standard repair jobs|Estimator|V|
|T13|Quoting and estimates|Follow up on open quotes|Estimator|S|
|T14|Quoting and estimates|Revise quotes after customer changes|Estimator|V|
|T15|Quoting and estimates|Record site survey measurements|Estimator|S|
|T16|Job prep and materials|Compile materials list per job|Estimator / office manager|S|
|T17|Job prep and materials|Arrange site access and keys|Schedulers|V|
|T18|Job prep and materials|Restock technician vans|Field technicians|S|
|T19|Job prep and materials|Track special-order parts arrivals|Office manager|V|
|T20|Job prep and materials|Prepare technician job packs|Schedulers|S|
|T21|Field paperwork|Write job completion reports|Field technicians|S|
|T22|Field paperwork|Fill in safety checklists|Field technicians|S|
|T23|Field paperwork|Collect customer sign-offs|Field technicians|S|
|T24|Field paperwork|Upload job photos to file|Field technicians|S|
|T25|Field paperwork|Record parts used per job|Field technicians|S|
|T26|Invoicing|Raise invoices from job sheets|Office manager|S|
|T27|Invoicing|Fix disputed invoice line items|Office manager|V|
|T28|Invoicing|Issue stage-payment invoices|Office manager|S|
|T29|Invoicing|Find uninvoiced completed jobs|Office manager|V|
|T30|Invoicing|Resend invoice copies on request|Office manager|S|
|T31|Collections and chasing|Send overdue payment reminders|Office manager|S|
|T32|Collections and chasing|Negotiate customer payment plans|Owners|V|
|T33|Collections and chasing|Record incoming customer payments|Office manager|S|
|T34|Collections and chasing|Chase failed card payments|Office manager|S|
|T35|Collections and chasing|Review the aged receivables list|Owners|V|
|T36|Purchasing and suppliers|Place supplier orders|Office manager|S|
|T37|Purchasing and suppliers|Match supplier bills to orders|Office manager|S|
|T38|Purchasing and suppliers|Chase late supplier deliveries|Office manager|V|
|T39|Purchasing and suppliers|Process returns to suppliers|Office manager|V|
|T40|Purchasing and suppliers|Set up new supplier accounts|Office manager|S|
|T41|Payroll and timesheets|Collect weekly technician timesheets|Office manager|S|
|T42|Payroll and timesheets|Correct timesheet errors and gaps|Office manager|V|
|T43|Payroll and timesheets|Run the payroll|Office manager|S|
|T44|Payroll and timesheets|Track overtime and on-call hours|Office manager|S|
|T45|Payroll and timesheets|Record staff leave requests|Office manager|S|
|T46|Licensing and compliance|Renew trade licences|Owners|S|
|T47|Licensing and compliance|Track technician certification expiries|Office manager|S|
|T48|Licensing and compliance|Apply for job permits|Estimator|V|
|T49|Licensing and compliance|Send insurance certificates to clients|Office manager|S|
|T50|Licensing and compliance|File vehicle inspection records|Office manager|S|
|T51|Customer follow-up and reviews|Request online reviews after jobs|Office manager|S|
|T52|Customer follow-up and reviews|Process warranty claims|Office manager|V|
|T53|Customer follow-up and reviews|Handle customer complaints|Owners / office manager|V|
|T54|Customer follow-up and reviews|Send maintenance reminder messages|Schedulers|S|
|T55|Customer follow-up and reviews|Call customers after job completion|Schedulers|S|
|T56|Reporting and owner admin|Compile the weekly jobs report|Office manager|S|
|T57|Reporting and owner admin|Review technician productivity figures|Owners|V|
|T58|Reporting and owner admin|Prepare month-end bookkeeping pack|Office manager|S|
|T59|Reporting and owner admin|Run weekly team meetings|Owners|S|
|T60|Reporting and owner admin|Answer accountant queries|Owners|V|

Mix: 39 S, 21 V.

## Changelog vs taxonomy_draft.md (16 Nov)

Four pairs looked like the same work under two names, which is the one thing that makes a Pareto misleading. In each pair one row was replaced with a clearly different task, and the replaced name became an alternate.

|id|draft|final|why|
|---|---|---|---|
|T10|Text customers technician arrival times|Balance technician weekly workloads|Too close to T07 Confirm next-day appointments (both are appointment messages to customers)|
|T17|Stage parts for next-day jobs|Arrange site access and keys|Too close to T18 Restock technician vans (both load parts into vans)|
|T35|Escalate long-overdue accounts|Review the aged receivables list|Too close to T31 Send overdue payment reminders (both chase the same overdue customers)|
|T52|Respond to online reviews|Process warranty claims|Too close to T53 Handle customer complaints (both answer unhappy customers)|

## Checks run on the final 60

- 60 rows, ids T01 to T60, twelve functions in a fixed order, five rows each
- Every name is a verb plus an object and under six words
- No exact duplicates. Remaining shared words, such as "job", "weekly" and "payments", are different work. Each pair was read and kept on purpose
- No money words anywhere, not even inside another word. The list includes worth, value and price
- Same 60 names as `recurring_task` in `illustrative_values.csv` (checked by script)
