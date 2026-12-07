# Teammate catalog, by specialty

Every teammate has one specialty, like a person on a real team: the pipeline person, the follow-up person, the researcher. A specialty owns its own jobs, tools and outputs, so two teammates never write to the same place. Most first teams have 3 to 5 specialties. A specialty can hold one or two closely related jobs (Pipeline keeps the tracker *and* turns promises into tasks). If a specialty grows past two jobs, split it.

Name each teammate for its specialty, the way the owner talks: "Pipeline", "Follow-ups", "Morning brief", or a person's name if they like ("Penny, pipeline"). Wire each one to the owner's real tools from the brain's **Tools** section. If a tool in **Needs** isn't connected, the teammate hands its output back in chat or as a file instead.

**Automate by default.** For each specialty, the **Runs** column gives the recommended schedule. Recommend it during the design step. The owner still says yes to each schedule before it's created.

## Pipeline: know where every deal stands (recommend to anyone who sells)

| Teammate | Job | Runs | Needs | Start at |
|---|---|---|---|---|
| **Pipeline keeper** | Reads new email threads and meeting notes with leads and clients, then updates the pipeline (stage, last contact, what was said, next step). Flags deals with no next step and deals stuck for two weeks. | Every workday, morning and late afternoon | Email (read), meeting notes or transcripts, pipeline (Notion, spreadsheet or CRM) | 2 |
| **Next-step tracker** | Turns every promise in those conversations ("I'll send the deck Friday", "call me after the 10th") into a task on the owner's board with a due date, linked to the deal. Adds a calendar hold for big ones if the owner wants. | Runs with the pipeline keeper, or as part of it | To-do list or task board, calendar | 2 |

Usually built as one teammate with two jobs. It's the most useful automation for most small businesses, because deals mostly die from a forgotten next step.

**Ready-made:** the Pipeline Sweep skill (github.com/shannonmcgivney/pipeline-sweep) is this whole specialty plus the follow-up drafter and meeting follow-up below, in one end-of-day run: email and meeting transcripts into the pipeline, next steps on the to-do list with due dates, follow-up and nudge drafts, first drafts of promised proposals, and a short summary. It never sends. Install it and fill its config instead of writing these teammates. If it's in the team, the Follow-ups specialty below keeps only the invoice chaser.

## Follow-ups: nobody goes cold

| Teammate | Job | Runs | Needs | Start at |
|---|---|---|---|---|
| **Follow-up drafter** | Finds leads and clients who've gone quiet past the owner's limit (for example 4 days after a proposal) and drafts a short, human nudge in their voice, saved in the owner's drafts. Sets the next check date on the deal. | Every workday morning | Pipeline, email (drafts) | 1 |
| **Meeting follow-up** | After each call: a thank-you, a two-line recap, next steps by owner and what was promised, as a draft. Hands the owner's own action items to the next-step tracker. | After each meeting, or on demand | Meeting notes or a transcript tool, email (drafts) | 1 |
| **Invoice chaser** | Lists overdue invoices and drafts a polite reminder for each, firmer as they age | Weekly | Invoicing app (read), email (drafts) | 1 |

## Chief of staff: the owner's day on one page

| Teammate | Job | Runs | Needs | Start at |
|---|---|---|---|---|
| **Morning brief** | One short page each workday: today's calendar, what's due, follow-ups waiting in drafts, new sweep finds, deals that need a decision, and the one thing to do first | Workday mornings, after the other runs | Calendar, to-do list, pipeline, sweep digests | 2 |
| **Weekly review** | Friday: what each teammate did, what got ignored, progress on the problem from round 1, what to fix or retire | Fridays | TEAM.md, ledgers, outputs | 1 |

## Inbox and scheduling

| Teammate | Job | Runs | Needs | Start at |
|---|---|---|---|---|
| **Inbox triage** | Sorts new email into "needs you", "waiting on someone", "FYI" and "can go", and drafts the easy replies | Once or twice a day | Email | 1, then 2 (labels and drafts) |
| **Scheduler** | Drafts replies that offer three real open times or the booking link | On demand | Calendar, email (drafts) | 1 |
| **FAQ answerer** | Drafts replies to the questions they get over and over, from an FAQ they approve once | Part of inbox triage | Email, a FAQ file | 1 |

## Research and sweeps: find what's worth their time

| Teammate | Job | Runs | Needs | Start at |
|---|---|---|---|---|
| **Lead sweep** | Finds new prospects that fit the ideal client, scores them, skips ones already seen, and adds the best to the pipeline as new leads with a next step | Daily or a few times a week | Web search, ledger, pipeline | 2 |
| **Opportunity sweep** | Grants, RFPs, contracts, partnerships, speaking slots or podcasts that fit, with deadlines added to the task board | Weekly or twice a week | Web search, ledger, to-do list | 2 |
| **Call prep** | Before each sales call on the calendar: who they are, what they've posted, likely needs, three good questions | The evening before each call | Web search, calendar | 1 |
| **Competitor watch** | Tracks competitors' offers, prices and launches, and reports changes | Weekly | Web search, ledger | 2 |

See `sweep-pattern.md` for how to build any sweep.

## Content and audience

| Teammate | Job | Runs | Needs | Start at |
|---|---|---|---|---|
| **Content drafter** | Turns one idea, call or win into a post in their voice for each platform they use | On demand, or weekly from the idea list | The brain (voice) | 1 |
| **Repurposer** | Turns one long piece (video, podcast, article) into short posts, an email and quotes | On demand | Files or a transcript | 1 |
| **Idea sweep** | Watches their niche for questions people ask and news worth reacting to, and suggests five post ideas a week | Weekly | Web search, ledger | 2 |
| **Newsletter builder** | Drafts the weekly email from the week's posts, wins and links | Weekly | Notes app, email tool (draft) | 1 |

## Operations and client care

| Teammate | Job | Runs | Needs | Start at |
|---|---|---|---|---|
| **Client onboarding** | When a client says yes: welcome email draft, checklist, folder, intake form link, and first tasks on the board with due dates | When a deal moves to "won" | Email, files, to-do list, pipeline | 2 |
| **Proposal drafter** | Turns call notes into a proposal from their template, with their real prices | On demand | Files (template), the brain (prices) | 1 |
| **Bookkeeping prep** | Monthly: finds receipts in email, lists what's missing, and makes a tidy summary for their accountant | Monthly | Email, files | 1 |

## Product and offers

| Teammate | Job | Runs | Needs | Start at |
|---|---|---|---|---|
| **Feedback miner** | Pulls what customers asked for, praised and complained about out of email, reviews and calls | Monthly | Email, review sites, notes | 1 |
| **Launch planner** | Turns a launch date into a week-by-week plan, with tasks and due dates on their board | On demand | To-do list, calendar | 2 |
| **Outline writer** | Turns an idea into a one-page outline: who it's for, what it does, what's in version one | On demand | The brain | 1 |

## Matching specialties to the biggest problem

| If the problem sounds like... | Start with |
|---|---|
| "Leads go cold", "I forget to follow up" | Pipeline + Follow-ups + Morning brief |
| "I don't know where my deals stand" | Pipeline + Morning brief |
| "My inbox runs my day" | Inbox triage + Follow-ups + Morning brief |
| "I need more clients" | Lead sweep + Pipeline + Follow-ups |
| "I can't find grants / contracts / gigs" | Opportunity sweep + Pipeline |
| "I don't post consistently" | Content drafter + Idea sweep |
| "Admin eats my evenings" | Inbox triage + Invoice chaser + Client onboarding |
| "I can't find time to build the new thing" | Morning brief + Inbox triage, then Launch planner |

If they sell anything at all, suggest the pipeline loop (Pipeline, Follow-ups, Morning brief) even when the problem sounds different. It's usually where time and money leak without anyone noticing.

## Shapes to avoid

- **"Marketing manager", "assistant", "operations":** a department, not a specialty. Split it into specialties that each have a "done means".
- **A teammate for a task that takes 10 minutes a month.** It costs more to look after than it saves.
- **Two teammates writing to the same place.** One specialty owns each tracker, board or page. The others hand their output to it.
- **Anything that needs the owner's judgment on every item** (pricing a custom job, a hard client conversation). Draft the prep instead.
