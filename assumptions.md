# Assumptions

Illustrative. These are our assumptions for an example 14 person firm, not measurements of any real business. Replace them with your own.

The sixty task names and every value below are inputs Beagle AI chose and published, not measurements of any real business. The ranking method is what transfers to the reader, not any of these numbers.

Prepared by Beagle AI. Illustrative example only.

## The illustrative firm

Illustrative. One home services firm, used so a reader can see the sheet already filled.

| What | Set to | Why this figure |
| --- | --- | --- |
| People in the firm | 14 | Big enough that office work repeats, and small enough that one office still does it by hand. |
| Office manager | 1 | One person runs the office tasks in this example. Counted across the rows below, that day is full. That is intentional: the example should show a busy office. It is an input, not a time study. |
| Schedulers | 2 | Two people share booking, dispatch, and the day-of changes. The dropdown name on the sheet is Scheduler. |
| Estimator | 1 | One person writes the quotes and the materials lists. |
| Field technicians | 8 | Eight people complete the jobs. This example uses about two jobs each on a typical day. |
| Owners | 2 | Two owners keep the judgements that are rare or sensitive. The dropdown name on the sheet is Owner. |

Who does it is one of the five names on the sheet's role list: Office manager, Scheduler, Estimator, Field technician, Owner. One name per row.

These shared counts are the spine of the sixty rows. A row that says 16 times a Day is once per completed job.

| Shared count | Set to | Why this figure |
| --- | --- | --- |
| Completed jobs on a typical day | 16 | Eight technicians, about two jobs each. Job paperwork, job packs, and next-day confirmations use this count. For invoicing, it applies only to T26 Raise invoices from job sheets. It does not apply to T27, T28, T29 or T30. |
| Jobs booked that day | 12 | Some of the 16 completions were booked on an earlier day, so bookings and completions are not the same number. |
| Inbound calls that day | 18 | More calls than bookings, because many calls are questions or existing customers. |
| New customers that day | 4 | Four of the 12 bookings are people not already on file. |
| Post-job phone calls | 8 | Half of the 16 jobs. |
| Review messages | 8 | The other half. A message and a phone call are different tasks, so they are not both counted on the same job. |

## Working weeks per year

Illustrative.

| What | Set to | Why this figure |
| --- | --- | --- |
| Working weeks per year | 48 | The firm's planning year, with four weeks away from the tools. This is the figure in SETTINGS for working weeks. The period lookup below does not use it. |

The formulas convert a period with the lookup, not with 48. Five times 48 would be 240 days, and that is not the Day figure. Day stays 260 because the lookup is five days times 52 weeks. Both figures are published so a reader can see the difference and disagree with either one.

## Period to times per year

Illustrative. How many times, multiplied by the number below, is times per year. The arithmetic matches the lookup on SETTINGS.

| Period | Times per year | Arithmetic | Why this figure |
| --- | --- | --- | --- |
| Day | 260 | 5 working days x 52 weeks = 260 | Five working days in the lookup week, times 52 lookup weeks. Not 5 times 48. |
| Week | 52 | 52 weeks in a year = 52 | One count in each week of a 52-week lookup year. |
| Month | 12 | 12 months in a year = 12 | Twelve months. |
| Quarter | 4 | 4 quarters in a year = 4 | Four quarters. |
| Year | 1 | once a year = 1 | The count is already the yearly count. |

## Minutes per occurrence and how many times

Illustrative. Every who, minute count, frequency, period, variability score, and note in this table is the same text or the same number as `illustrative_values.csv`. The sixty task names are unchanged.

Annual hours, rank, share, volume score, and quadrant are not in this table. The workbook computes them from these inputs.

Two inputs were set so a chart can be read. The booking row is 12 times 6 minutes, and the route-reshuffle row is 4 times 18 minutes. Both are 72 minutes in the day, so they tie on hours and sit in different quadrants: one is stable, one is a judgement. The once-a-year and once-a-quarter rows stay on the list so the example has a tail. Concentration only shows against small tasks as well as large ones.

| ID | Function | Recurring task | Who does it | Minutes per occurrence | How many times | Per | Variability score | Why this figure |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| T01 | Phones and intake | Triage inbound service calls | Office manager | 8 | 18 | Day | 5 | Office manager, 8 minutes, 18 times a Day. Many calls are questions rather than new jobs, and the person has to decide what each call is. Score 5. |
| T02 | Phones and intake | Return missed-call voicemails | Scheduler | 3 | 6 | Day | 2 | Scheduler, 3 minutes, 6 times a Day. Returning a missed call follows the same callback steps. Score 2. |
| T03 | Phones and intake | Log new customer details | Scheduler | 6 | 4 | Day | 2 | Scheduler, 6 minutes, 4 times a Day. A new customer is logged into the same fields each time. Score 2. |
| T04 | Phones and intake | Screen after-hours emergency calls | Owner | 12 | 4 | Week | 5 | Owner, 12 minutes, 4 times a Week. After-hours emergencies are occasional, and each call is an exception. Score 5. |
| T05 | Phones and intake | Answer website enquiry forms | Office manager | 7 | 3 | Day | 2 | Office manager, 7 minutes, 3 times a Day. A website form gets the same reply each time. Score 2. |
| T06 | Scheduling and dispatch | Book jobs into the calendar | Scheduler | 6 | 12 | Day | 2 | Scheduler, 6 minutes, 12 times a Day. Booking a job uses the same calendar steps. Twelve times 6 is 72 minutes in the day, the same daily total as the route reshuffle, so those two rows are meant to tie on hours and sit in different quadrants. Score 2. |
| T07 | Scheduling and dispatch | Confirm next-day appointments | Scheduler | 2 | 16 | Day | 1 | Scheduler, 2 minutes, 16 times a Day. One confirmation for each completed-day job, sent as a fixed message. Score 1. |
| T08 | Scheduling and dispatch | Reshuffle routes after cancellations | Scheduler | 18 | 4 | Day | 5 | Scheduler, 18 minutes, 4 times a Day. One cancellation moves several jobs, so the steps are not stable. Four times 18 is 72 minutes in the day, matching the booking row on purpose. Score 5. |
| T09 | Scheduling and dispatch | Dispatch urgent jobs to technicians | Scheduler | 10 | 3 | Day | 4 | Scheduler, 10 minutes, 3 times a Day. An urgent job means choosing which technician is free. Score 4. |
| T10 | Scheduling and dispatch | Balance technician weekly workloads | Scheduler | 30 | 1 | Week | 4 | Scheduler, 30 minutes, 1 time a Week. Balancing eight technicians is a planning judgement, done once a week. Score 4. |
| T11 | Quoting and estimates | Draft written quotes from notes | Estimator | 25 | 2 | Day | 2 | Estimator, 25 minutes, 2 times a Day. A standard quote is written from notes onto a template. Score 2. |
| T12 | Quoting and estimates | Scope non-standard repair jobs | Estimator | 45 | 1 | Day | 5 | Estimator, 45 minutes, 1 time a Day. A non-standard repair is scoped differently each time. Score 5. |
| T13 | Quoting and estimates | Follow up on open quotes | Estimator | 5 | 6 | Day | 2 | Estimator, 5 minutes, 6 times a Day. Follow-up on quotes still open is the same short check. Score 2. |
| T14 | Quoting and estimates | Revise quotes after customer changes | Estimator | 20 | 2 | Day | 4 | Estimator, 20 minutes, 2 times a Day. A customer change means the quote has to be reworked, and the change differs. Score 4. |
| T15 | Quoting and estimates | Record site survey measurements | Estimator | 20 | 1 | Day | 2 | Estimator, 20 minutes, 1 time a Day. A site survey records the same measurements each time. Score 2. |
| T16 | Job prep and materials | Compile materials list per job | Estimator | 10 | 8 | Day | 2 | Estimator, 10 minutes, 8 times a Day. A materials list is compiled from the quote. The other jobs repeat parts already on the van. Score 2. |
| T17 | Job prep and materials | Arrange site access and keys | Scheduler | 12 | 3 | Day | 4 | Scheduler, 12 minutes, 3 times a Day. Keys and site access depend on the site and the customer. Score 4. |
| T18 | Job prep and materials | Restock technician vans | Field technician | 25 | 8 | Week | 2 | Field technician, 25 minutes, 8 times a Week. Each of the eight vans is restocked once a week, on the same checklist. Score 2. |
| T19 | Job prep and materials | Track special-order parts arrivals | Office manager | 10 | 3 | Week | 4 | Office manager, 10 minutes, 3 times a Week. A special-order arrival is chased differently each time. Score 4. |
| T20 | Job prep and materials | Prepare technician job packs | Scheduler | 6 | 16 | Day | 1 | Scheduler, 6 minutes, 16 times a Day. One job pack for each job, with the same contents. Score 1. |
| T21 | Field paperwork | Write job completion reports | Field technician | 8 | 16 | Day | 2 | Field technician, 8 minutes, 16 times a Day. One completion report for each job, on the same form. Score 2. |
| T22 | Field paperwork | Fill in safety checklists | Field technician | 4 | 16 | Day | 1 | Field technician, 4 minutes, 16 times a Day. One safety checklist for each job, the same boxes. Score 1. |
| T23 | Field paperwork | Collect customer sign-offs | Field technician | 3 | 16 | Day | 2 | Field technician, 3 minutes, 16 times a Day. One customer sign-off for each job, the same signature step. Score 2. |
| T24 | Field paperwork | Upload job photos to file | Field technician | 4 | 16 | Day | 2 | Field technician, 4 minutes, 16 times a Day. One photo upload for each job, the same folder steps. Score 2. |
| T25 | Field paperwork | Record parts used per job | Field technician | 5 | 16 | Day | 3 | Field technician, 5 minutes, 16 times a Day. Parts used are recorded once per job. The list is mostly the same, and a person still checks it. Score 3. |
| T26 | Invoicing | Raise invoices from job sheets | Office manager | 6 | 16 | Day | 2 | Office manager, 6 minutes, 16 times a Day. One invoice is raised from each completed job sheet. Score 2. |
| T27 | Invoicing | Fix disputed invoice line items | Office manager | 20 | 3 | Week | 5 | Office manager, 20 minutes, 3 times a Week. A disputed invoice is different each time, and it does not happen every day. Score 5. |
| T28 | Invoicing | Issue stage-payment invoices | Office manager | 15 | 2 | Week | 2 | Office manager, 15 minutes, 2 times a Week. A stage-payment invoice follows the same shape. Score 2. |
| T29 | Invoicing | Find uninvoiced completed jobs | Office manager | 25 | 1 | Week | 4 | Office manager, 25 minutes, 1 time a Week. Finding a completed job with no invoice is an exception hunt. Score 4. |
| T30 | Invoicing | Resend invoice copies on request | Office manager | 5 | 2 | Day | 1 | Office manager, 5 minutes, 2 times a Day. Resending an invoice copy is the same action. Score 1. |
| T31 | Collections and chasing | Send overdue payment reminders | Office manager | 6 | 4 | Week | 2 | Office manager, 6 minutes, 4 times a Week. An overdue reminder uses the same wording. Score 2. |
| T32 | Collections and chasing | Negotiate customer payment plans | Owner | 25 | 1 | Week | 5 | Owner, 25 minutes, 1 time a Week. Arranging how a customer will pay is a different conversation each time. Score 5. |
| T33 | Collections and chasing | Record incoming customer payments | Office manager | 4 | 8 | Day | 1 | Office manager, 4 minutes, 8 times a Day. An incoming payment is recorded in the same fields. Score 1. |
| T34 | Collections and chasing | Chase failed card payments | Office manager | 8 | 2 | Week | 3 | Office manager, 8 minutes, 2 times a Week. A failed card payment is chased with mostly the same steps, and a person still checks it. Score 3. |
| T35 | Collections and chasing | Review the aged receivables list | Owner | 20 | 1 | Month | 4 | Owner, 20 minutes, 1 time a Month. Each account on the aged list needs a judgement. Score 4. |
| T36 | Purchasing and suppliers | Place supplier orders | Office manager | 12 | 1 | Day | 2 | Office manager, 12 minutes, 1 time a Day. The supplier order run follows a list. Score 2. |
| T37 | Purchasing and suppliers | Match supplier bills to orders | Office manager | 15 | 3 | Week | 2 | Office manager, 15 minutes, 3 times a Week. Matching a supplier bill to an order is the same check. Score 2. |
| T38 | Purchasing and suppliers | Chase late supplier deliveries | Office manager | 12 | 2 | Week | 4 | Office manager, 12 minutes, 2 times a Week. A late delivery is chased for a different reason each time. Score 4. |
| T39 | Purchasing and suppliers | Process returns to suppliers | Office manager | 20 | 1 | Week | 4 | Office manager, 20 minutes, 1 time a Week. A return to a supplier depends on what went wrong. Score 4. |
| T40 | Purchasing and suppliers | Set up new supplier accounts | Office manager | 30 | 1 | Quarter | 2 | Office manager, 30 minutes, 1 time a Quarter. A new supplier account uses the same form, and it is rare. Score 2. |
| T41 | Payroll and timesheets | Collect weekly technician timesheets | Office manager | 20 | 1 | Week | 2 | Office manager, 20 minutes, 1 time a Week. Collecting eight timesheets is the same Friday routine. Score 2. |
| T42 | Payroll and timesheets | Correct timesheet errors and gaps | Office manager | 15 | 1 | Week | 4 | Office manager, 15 minutes, 1 time a Week. Timesheet gaps are different each week. Score 4. |
| T43 | Payroll and timesheets | Run the payroll | Office manager | 45 | 1 | Week | 2 | Office manager, 45 minutes, 1 time a Week. The payroll run follows the same sequence. Score 2. |
| T44 | Payroll and timesheets | Track overtime and on-call hours | Office manager | 10 | 1 | Week | 2 | Office manager, 10 minutes, 1 time a Week. Overtime and on-call hours are recorded the same way. Score 2. |
| T45 | Payroll and timesheets | Record staff leave requests | Office manager | 8 | 2 | Week | 2 | Office manager, 8 minutes, 2 times a Week. A leave request uses the same form. Score 2. |
| T46 | Licensing and compliance | Renew trade licences | Owner | 40 | 1 | Year | 2 | Owner, 40 minutes, 1 time a Year. Trade licences are renewed on the same form. Score 2. |
| T47 | Licensing and compliance | Track technician certification expiries | Office manager | 15 | 1 | Month | 2 | Office manager, 15 minutes, 1 time a Month. Certification expiries are checked on a list. Score 2. |
| T48 | Licensing and compliance | Apply for job permits | Estimator | 30 | 2 | Week | 5 | Estimator, 30 minutes, 2 times a Week. A permit application changes with the council and the job. Score 5. |
| T49 | Licensing and compliance | Send insurance certificates to clients | Office manager | 10 | 2 | Week | 1 | Office manager, 10 minutes, 2 times a Week. An insurance certificate goes out as the same file. Score 1. |
| T50 | Licensing and compliance | File vehicle inspection records | Office manager | 15 | 1 | Quarter | 1 | Office manager, 15 minutes, 1 time a Quarter. Vehicle inspection records are filed as the same pack. Score 1. |
| T51 | Customer follow-up and reviews | Request online reviews after jobs | Office manager | 3 | 8 | Day | 1 | Office manager, 3 minutes, 8 times a Day. A review message goes to half of the 16 jobs, as the same text. The other half get a phone call instead. Score 1. |
| T52 | Customer follow-up and reviews | Process warranty claims | Office manager | 25 | 2 | Week | 5 | Office manager, 25 minutes, 2 times a Week. A warranty claim is different each time. Score 5. |
| T53 | Customer follow-up and reviews | Handle customer complaints | Owner | 20 | 2 | Week | 5 | Owner, 20 minutes, 2 times a Week. A customer complaint is different each time. Score 5. |
| T54 | Customer follow-up and reviews | Send maintenance reminder messages | Scheduler | 4 | 4 | Week | 1 | Scheduler, 4 minutes, 4 times a Week. A maintenance reminder is the same message, sent as a small batch. Score 1. |
| T55 | Customer follow-up and reviews | Call customers after job completion | Scheduler | 6 | 8 | Day | 2 | Scheduler, 6 minutes, 8 times a Day. A post-job call covers the other half of the 16 jobs, with the same questions. Score 2. |
| T56 | Reporting and owner admin | Compile the weekly jobs report | Office manager | 30 | 1 | Week | 2 | Office manager, 30 minutes, 1 time a Week. The jobs report uses the same layout. Score 2. |
| T57 | Reporting and owner admin | Review technician productivity figures | Owner | 25 | 1 | Week | 4 | Owner, 25 minutes, 1 time a Week. Reviewing technician productivity is a judgement, not a fixed form. Score 4. |
| T58 | Reporting and owner admin | Prepare month-end bookkeeping pack | Office manager | 60 | 1 | Month | 2 | Office manager, 60 minutes, 1 time a Month. The month-end pack follows the same checklist. Score 2. |
| T59 | Reporting and owner admin | Run weekly team meetings | Owner | 45 | 1 | Week | 2 | Owner, 45 minutes, 1 time a Week. The team meeting follows a standing agenda. Score 2. |
| T60 | Reporting and owner admin | Answer accountant queries | Owner | 20 | 1 | Month | 5 | Owner, 20 minutes, 1 time a Month. Accountant questions are different each time. Score 5. |

## Variability scores

Illustrative. The score is an input Beagle AI chose, on a scale of 1 to 5. It is the one figure a reader is asked to judge again for their own tasks.

A score of 1, 2, or 3 means the steps are stable. A score of 4 or 5 means the task often needs a judgement or an exception. The sheet treats a variability score of 4 or 5, on a high-volume row, as Standardise first rather than the first task to automate. High volume here means the lookup produces at least 250 times a year.

| Score | What we mean |
| --- | --- |
| 1 | Same steps. A new person with a one-page sheet could do this without asking. |
| 2 | Same steps, with small differences from one instance to the next. |
| 3 | Mostly the same steps. A person still checks before finishing. |
| 4 | Often needs a judgement, an exception, or a phone call. |
| 5 | Almost every instance is different. |

Every score below is the same number as the task table and as `illustrative_values.csv`.

| ID | Recurring task | Variability score | What the score means |
| --- | --- | --- | --- |
| T01 | Triage inbound service calls | 5 | Almost every instance is different. |
| T02 | Return missed-call voicemails | 2 | Same steps, with small differences from one instance to the next. |
| T03 | Log new customer details | 2 | Same steps, with small differences from one instance to the next. |
| T04 | Screen after-hours emergency calls | 5 | Almost every instance is different. |
| T05 | Answer website enquiry forms | 2 | Same steps, with small differences from one instance to the next. |
| T06 | Book jobs into the calendar | 2 | Same steps, with small differences from one instance to the next. |
| T07 | Confirm next-day appointments | 1 | Same steps. A new person with a one-page sheet could do this without asking. |
| T08 | Reshuffle routes after cancellations | 5 | Almost every instance is different. |
| T09 | Dispatch urgent jobs to technicians | 4 | Often needs a judgement, an exception, or a phone call. |
| T10 | Balance technician weekly workloads | 4 | Often needs a judgement, an exception, or a phone call. |
| T11 | Draft written quotes from notes | 2 | Same steps, with small differences from one instance to the next. |
| T12 | Scope non-standard repair jobs | 5 | Almost every instance is different. |
| T13 | Follow up on open quotes | 2 | Same steps, with small differences from one instance to the next. |
| T14 | Revise quotes after customer changes | 4 | Often needs a judgement, an exception, or a phone call. |
| T15 | Record site survey measurements | 2 | Same steps, with small differences from one instance to the next. |
| T16 | Compile materials list per job | 2 | Same steps, with small differences from one instance to the next. |
| T17 | Arrange site access and keys | 4 | Often needs a judgement, an exception, or a phone call. |
| T18 | Restock technician vans | 2 | Same steps, with small differences from one instance to the next. |
| T19 | Track special-order parts arrivals | 4 | Often needs a judgement, an exception, or a phone call. |
| T20 | Prepare technician job packs | 1 | Same steps. A new person with a one-page sheet could do this without asking. |
| T21 | Write job completion reports | 2 | Same steps, with small differences from one instance to the next. |
| T22 | Fill in safety checklists | 1 | Same steps. A new person with a one-page sheet could do this without asking. |
| T23 | Collect customer sign-offs | 2 | Same steps, with small differences from one instance to the next. |
| T24 | Upload job photos to file | 2 | Same steps, with small differences from one instance to the next. |
| T25 | Record parts used per job | 3 | Mostly the same steps. A person still checks before finishing. |
| T26 | Raise invoices from job sheets | 2 | Same steps, with small differences from one instance to the next. |
| T27 | Fix disputed invoice line items | 5 | Almost every instance is different. |
| T28 | Issue stage-payment invoices | 2 | Same steps, with small differences from one instance to the next. |
| T29 | Find uninvoiced completed jobs | 4 | Often needs a judgement, an exception, or a phone call. |
| T30 | Resend invoice copies on request | 1 | Same steps. A new person with a one-page sheet could do this without asking. |
| T31 | Send overdue payment reminders | 2 | Same steps, with small differences from one instance to the next. |
| T32 | Negotiate customer payment plans | 5 | Almost every instance is different. |
| T33 | Record incoming customer payments | 1 | Same steps. A new person with a one-page sheet could do this without asking. |
| T34 | Chase failed card payments | 3 | Mostly the same steps. A person still checks before finishing. |
| T35 | Review the aged receivables list | 4 | Often needs a judgement, an exception, or a phone call. |
| T36 | Place supplier orders | 2 | Same steps, with small differences from one instance to the next. |
| T37 | Match supplier bills to orders | 2 | Same steps, with small differences from one instance to the next. |
| T38 | Chase late supplier deliveries | 4 | Often needs a judgement, an exception, or a phone call. |
| T39 | Process returns to suppliers | 4 | Often needs a judgement, an exception, or a phone call. |
| T40 | Set up new supplier accounts | 2 | Same steps, with small differences from one instance to the next. |
| T41 | Collect weekly technician timesheets | 2 | Same steps, with small differences from one instance to the next. |
| T42 | Correct timesheet errors and gaps | 4 | Often needs a judgement, an exception, or a phone call. |
| T43 | Run the payroll | 2 | Same steps, with small differences from one instance to the next. |
| T44 | Track overtime and on-call hours | 2 | Same steps, with small differences from one instance to the next. |
| T45 | Record staff leave requests | 2 | Same steps, with small differences from one instance to the next. |
| T46 | Renew trade licences | 2 | Same steps, with small differences from one instance to the next. |
| T47 | Track technician certification expiries | 2 | Same steps, with small differences from one instance to the next. |
| T48 | Apply for job permits | 5 | Almost every instance is different. |
| T49 | Send insurance certificates to clients | 1 | Same steps. A new person with a one-page sheet could do this without asking. |
| T50 | File vehicle inspection records | 1 | Same steps. A new person with a one-page sheet could do this without asking. |
| T51 | Request online reviews after jobs | 1 | Same steps. A new person with a one-page sheet could do this without asking. |
| T52 | Process warranty claims | 5 | Almost every instance is different. |
| T53 | Handle customer complaints | 5 | Almost every instance is different. |
| T54 | Send maintenance reminder messages | 1 | Same steps. A new person with a one-page sheet could do this without asking. |
| T55 | Call customers after job completion | 2 | Same steps, with small differences from one instance to the next. |
| T56 | Compile the weekly jobs report | 2 | Same steps, with small differences from one instance to the next. |
| T57 | Review technician productivity figures | 4 | Often needs a judgement, an exception, or a phone call. |
| T58 | Prepare month-end bookkeeping pack | 2 | Same steps, with small differences from one instance to the next. |
| T59 | Run weekly team meetings | 2 | Same steps, with small differences from one instance to the next. |
| T60 | Answer accountant queries | 5 | Almost every instance is different. |

## Recovery fractions

Illustrative. The waterfall uses three fractions. Each one is a fraction of the hours in one task: the first, second, and third task in the Automate first quadrant, in workbook rank order. They are not the three largest tasks by hours. In this example those three tasks are Write job completion reports, Prepare technician job packs, and Raise invoices from job sheets.

Each fraction is deliberately conservative. It is the share of that one task's hours that follows a fixed rule, not the whole task. The rest stays with a person. These are inputs we chose for the example, not results.

The reader can change each fraction. They sit on the ASSUMPTIONS sheet, and the waterfall reads them from there.

| Step | Set to | Why this figure | Status |
| --- | --- | --- | --- |
| First recovery fraction | 0.25 | Write job completion reports. Same form every job, but the technician still writes what was done on site. Only the fixed fields, such as customer, address, job type and date, follow a rule, so a quarter. | Reviewed by Beagle AI on 24 Nov 2026 |
| Second recovery fraction | 0.4 | Prepare technician job packs. Same contents for every job (variability 1), so most of the assembly follows a rule. The scheduler still checks each pack before it goes out, so under half. | Reviewed by Beagle AI on 24 Nov 2026 |
| Third recovery fraction | 0.25 | Raise invoices from job sheets. Invoice lines can be drafted from the job sheet, but each one still needs a person to check it against the sheet before it goes out, so a quarter. | Reviewed by Beagle AI on 24 Nov 2026 |

**Why 0.40 is the highest.** Job packs repeat the most content each time: site info, checklists and parts lists. Templating therefore recovers a larger share of this task than of the other two. Beagle AI reviewed this figure on 24 Nov 2026.

**The recovered hours overlap.** Invoices are often built from job completion reports, so some of the same hours are counted twice. The 409.1 h is an upper-bound illustrative sum. It is not strictly additive.

*Recovery fraction: the share of a task's annual hours that standardising or templating could recover. It covers standardising and templating only, not software automation. The values are illustrative assumptions, not measured results.*

## Sign-off

Checked by Beagle AI on 24 Nov 2026. All four points hold:
1. Every pre-filled value in TASK AUDIT appears on ASSUMPTIONS with the same number.
2. SETTINGS!B4 is blank and unlocked, and no chart or ranking column reads it or column Q.
3. There is no money figure anywhere, in any cell, label, subtitle, note or spare column.
4. ASSUMPTIONS states plainly that the task list and the values are inputs Beagle AI chose, not measurements of any real business, and that the ranking method is what transfers to the reader.

Recovery fractions (0.25, 0.40, 0.25) reviewed by Beagle AI on 24 Nov 2026.
