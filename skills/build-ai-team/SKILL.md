---
name: build-ai-team
description: Sets up a business owner's first AI team - a shared brain they can reach from any device plus 3 to 5 Claude "teammates" (skills), each with its own specialty, clear inputs, a "done means" and safe limits - built from what Claude already knows (memory, CLAUDE.md, brand files, connected tools) and a short interview about their biggest problem, the tools they already use and what should run on its own. Recommends scheduled automations by default - pipeline tracking from email and meetings, next steps added to their task board with due dates, follow-up drafts, a morning brief - and turns any recurring search (leads, grants, RFPs, partners, press) into a sweep that reports a scored digest. Use when someone says "build my AI team", "set up my agents", "I want Claude to run parts of my business", "what should I automate", "give me AI employees", "where do I start with skills", "track my pipeline", "build me a sweep", or is new to skills and wants a team, even if they don't say "team".
---

# Build your AI team

This sets up someone's first AI team the way a good manager would hire one: learn the business, find the biggest problem, see which tools the work already happens in, then hire a few specialists to solve that problem inside those tools, with as much of it as possible running on a schedule. Each teammate is a Claude skill with one specialty. They all read one shared brain, so nobody has to re-explain the business.

The finished team is:
- **The brain:** one page every teammate reads first (what they sell, to whom, the problem we're solving, voice, brand, tools, rules). It lives somewhere the owner can reach from their phone, plus a local copy for scheduled runs.
- **3 to 5 teammates:** skill folders, each with a specialty, a trigger or schedule, inputs, an output, a "done means" and a list of things it must never do.
- **`TEAM.md`:** the roster: who owns which specialty, when each one runs, and how much it may do alone.
- **Scheduled automations:** usually the pipeline loop (tracking conversations, next steps on the board with due dates, follow-up drafts, a morning brief), plus a sweep if there's something to find.

Start small. Three teammates that run every day are worth more than twelve that never get used.

`T=~/.claude/skills/build-ai-team` below. Keep the person's team files in `~/ai-team/` unless they name another folder. Keep that folder out of cloud-synced Desktop and Documents folders, because sync tools can copy a file while a script is still writing it. (Only the brain needs to travel. Step 4 covers how.)

## 0. Where you're running

- **Claude Code** (you can run shell commands and write to `~/.claude/skills/`): build the teammates straight into `~/.claude/skills/` and set up schedules there.
- **Claude.ai or the desktop chat** (no shell): do the same steps, but hand each teammate back as a zip they upload in Settings > Capabilities > Skills, and put the brain in a Project. Say plainly that scheduled automations work best in Claude Code or the desktop app's Scheduled tasks.

## 1. Read what Claude already knows (before asking anything)

Asking an owner questions Claude could have answered itself wastes the goodwill you need for the questions that matter. Go through `references/context-sources.md` and read everything that's there: memory, CLAUDE.md files, project folders, brand files, their website, existing skills and scheduled tasks. Also list which tools Claude can already reach: look at the connectors and MCP tools available in this session (names like Notion, Gmail, Google Calendar, Drive, Slack, HubSpot, Todoist, Asana) and note each one as "connected". A connected tool is one a teammate can use on day one.

Read names, descriptions and summaries. Don't open private client files or email bodies to build a profile. If memory or a file mentions health, money or ID details, leave them out of everything you write.

As you read, note admin a teammate could take over (follow-ups, scheduling, meeting notes, invoices, onboarding, reformatting content). Session and calendar titles often show it. You'll suggest the best of these in step 3, so the owner doesn't have to list their chores.

Write `~/ai-team/context.md` with three headings:
- **What I know** (with where you found each fact)
- **What I'm guessing** (and why)
- **What's missing**

Then show the person a short version, about ten lines, and ask them to correct it. Corrections here save a bad team later.

## 2. The interview (only the gaps)

Use `references/interview.md`. It has three short rounds, and each question says what it decides, so skip any question the context already answers. Ask one round at a time. Use a multiple-choice question tool if you have one (AskUserQuestion), with an "Other" answer always allowed.

1. **The biggest problem.** "What's the biggest problem or challenge we should point the team at first?" Then ask what it costs them today, and what they'd notice in a month if it were fixed. That "solved looks like" line is what the team is measured against.
2. **How they'll use it, and with what.** When and where they'll check in (laptop, phone, once a week) and how much the team may do without asking. Then map their tool stack with `references/tool-stack.md`: their to-do list or task board, notes and docs, files, email, calendar, pipeline or CRM, money and team chat. Confirm what you detected as connected and ask only about the rest. The team works inside the tools they already open every day, so this round decides where the brain lives, where tasks and due dates land and where results show up.
3. **What should run on its own.** Recommend the automations that fit, don't just offer them: the pipeline loop for anyone who sells (track every conversation, put each next step on their board with a due date, draft follow-ups when a lead goes quiet, a morning brief), and a sweep for anything they search for over and over. Ask which ones they want running and how often.

Stop once you have enough to design the team. Most people need 8 to 12 answers in total.

## 3. Design the team

Use `references/teammate-catalog.md`. It's organized by specialty (Pipeline, Follow-ups, Chief of staff, Inbox and scheduling, Research and sweeps, Content, Operations, Product) and has a table that matches common problems to the specialties to start with. Pick 3 to 5 teammates using these rules:

- **Each teammate is a specialist.** It owns one specialty, the way a person on a small team would: the pipeline person, the follow-up person, the researcher. A specialty can hold one or two closely related jobs. Name the teammate for its specialty ("Pipeline", "Follow-ups") or give it a person's name if the owner likes that.
- **Start with the biggest problem.** The first two teammates should go straight at it. Every teammate must either help solve it or clear admin out of the way so the owner can work on it. If you can't say which, cut it.
- **Suggest the admin you spotted** in step 1 when it fits, as part of a specialty (inbox triage, invoice chasing, onboarding).
- **Recommend the pipeline loop** to anyone who sells anything, even if their problem sounds different. Deals mostly die from a forgotten next step. Use the ready-made **Pipeline Sweep** skill (github.com/shannonmcgivney/pipeline-sweep) as the Pipeline teammate: one scheduled run covers the pipeline keeper, next-step tracker, follow-up drafter and meeting follow-up from the catalog. Write those from scratch only if the owner can't install it.
- **Schedule by default.** Give each teammate the recommended schedule from the catalog. Anything that has to be asked for every time is easy to forget.
- **One owner per place.** Only one specialty writes to the pipeline, one to each board or page. The others hand their output to it.
- **Set autonomy from `references/autonomy.md`.** Every teammate starts at level 1 (drafts only) or level 2 (organizes in their apps and reports: tasks, due dates, calendar holds, pipeline updates). Nothing sends, posts, pays, books meetings with others or deletes on its own at first.

Show the roster as a table: teammate, specialty, its job in one line, when it runs (schedule or phrase), autonomy level, and the tools it touches. Below it, show how the scheduled ones connect in a day (for example: 7:00 pipeline keeper updates deals and adds next steps → 7:15 follow-up drafter drafts nudges → 7:30 morning brief). Then list the teammates you considered and left out, with the reason. Wait for their yes or their changes before you build.

## 4. Build it

1. **The brain:** fill `assets/brain-template.md` from `context.md` and the interview. Keep it to one page. It must be reachable from their phone and claude.ai, not only this computer, so place it the way `references/tool-stack.md` says:
   - **They use Notion, Google Docs, Craft or Obsidian:** the main copy is a page there named "AI Team Brain", read through its connector.
   - **They don't use a notes app:** the main copy goes in a **Claude Project** named for the business (in the Project instructions, or as a Project file). Projects sync to the Claude phone app and claude.ai. Give them the steps, or create it if you have a tool for that.
   - **Always:** save `~/ai-team/BRAIN.md` too, with a line at the top saying where the main copy lives. Scheduled teammates read the local copy. Update both copies together whenever a core fact changes.

   In Claude Code, also add a line to `~/.claude/CLAUDE.md` saying business sessions should read the brain first (ask before you edit that file). Fill in the brain's **Tools** section: which app is the task board, how tasks and due dates are added, which calendar, where the pipeline lives and where results go. Every teammate follows it.
2. **The Pipeline teammate (Pipeline Sweep):** install it instead of writing one. In Claude Code:
   ```bash
   git clone https://github.com/shannonmcgivney/pipeline-sweep.git /tmp/pipeline-sweep && cp -R /tmp/pipeline-sweep/skills/pipeline-sweep ~/.claude/skills/
   ```
   In Claude.ai, give them the download link (https://github.com/shannonmcgivney/pipeline-sweep/releases/latest/download/pipeline-sweep.zip) and the upload steps. Then write its config at `~/.claude/pipeline-sweep/config.md` from its `assets/config-template.md`, filled from the brain and the interview (inbox, CRM and its stages, meeting tool, booking link, days of silence before a nudge, offers file, to-do app and projects), so its first run doesn't ask the owner the same questions again. Its own rules already cover reading the business facts, never sending and never deleting, so it doesn't need the teammate template.
3. **Each other teammate:** copy `assets/teammate-template.md` to `~/.claude/skills/<teammate-name>/SKILL.md` and fill it in, including its **Specialty**. Write the description so it triggers on the words the owner actually uses ("where are my deals", "who needs a follow-up", "chase my invoices"). Every teammate reads the brain first, lists what it must never do, and ends with a "done means" line someone could check.
4. **Each sweep:** follow `references/sweep-pattern.md`. It sets up a data folder, a scoring rubric written from their own definition of a great find, and the shared ledger script:
   ```bash
   python3 $T/scripts/sweep_ledger.py init --dir ~/ai-team/sweeps/<name> --title "<Sweep name>" --key org,title
   ```
5. **`TEAM.md`:** fill `assets/team-template.md` with the roster and the daily run order.
6. **Check the team** (leave Pipeline Sweep out; the check is for teammates you wrote):
   ```bash
   python3 $T/scripts/check_team.py ~/.claude/skills/<teammate-1> ~/.claude/skills/<teammate-2> ...
   ```
   Fix every FAIL. It checks that each teammate has a specialty, a proper description with trigger phrases, reads the brain, has a "done means" and a never-do list, and doesn't contain anything that looks like a password or key.

In Claude.ai, zip each teammate folder (`<name>/SKILL.md` at the top of the zip) and hand the zips back with upload steps.

## 5. Test each one with real work

Run every teammate once, right now, on something real: "run my pipeline sweep" on this week's lead emails and calls, yesterday's call for meeting follow-up, a live sweep. Show the owner the output: the updated pipeline rows, the tasks and due dates on their board, the drafts in their inbox. Ask what's wrong and fix the skill, not just this one output. A teammate nobody has seen work is a teammate nobody will trust.

For a sweep, the first run should find real items with working links, or say clearly that nothing passed and what it checked. An empty first run is fine. Invented leads are not.

## 6. Turn on the automations (ask first, then set them up)

Go through each scheduled teammate from the roster and recommend its schedule. Creating a schedule is a standing change on their computer, so get a clear yes for each one, then create it (Claude desktop: Scheduled; Claude Code: a scheduled task or routine; or their own scheduler). Tell them it runs only while the computer is awake, and how to pause it.

Order the runs so each one feeds the next (see `references/autonomy.md`): pipeline and sweeps first, then follow-up drafts, then the morning brief that sums it all up. Pipeline Sweep does the pipeline, next steps and follow-up drafts in one run; its own `references/schedule.md` suggests late afternoon after the last call, so the next morning's brief can pick up its summary. Anything left on demand should be something they'll naturally ask for.

Explain the promotion ladder in `references/autonomy.md`: after about five clean runs at one level, the owner can choose to move a teammate up. Never move a teammate up yourself.

## 7. Hand it over

Tell them, in a few lines:
- Each teammate's name, specialty and the phrase that calls it.
- What runs on its own, when, and what will be waiting for them each morning (and where).
- How to reach the brain from their phone (the Project or the notes page).
- The weekly 10-minute review: open `TEAM.md`, look at what each teammate did, and note what to fix. Then say "update <teammate>" with the notes.
- What to add next: the specialty for the second-biggest problem, a sweep, or a teammate for admin that's still landing on them.

Then log the build in `TEAM.md` under **Changes**, with the date.

## When they come back

- **"Add a teammate" / "hire someone for X":** run a short version of steps 2 to 6 for that one specialty.
- **"Review my team" / "how's my team doing":** read `TEAM.md`, each sweep's ledger status and recent outputs, then report progress on the problem, what's working, what's ignored and what to retire.
- **"Promote <teammate>":** check its last runs, explain what the next level would let it do, and change it only on their yes.
- **"New problem" / "my focus changed":** redo round 1, then look at the roster again. Some teammates may retire.
- **"Update <teammate>":** edit that skill with their notes and keep a dated line in its `## Lessons` section.

## What it won't do

- Send, post, publish, pay, book meetings with others, sign up or delete anything on the owner's behalf while you're building the team. Teammates that draft can be built now. Teammates that act need the owner's yes at every send until they promote them.
- Store passwords, API keys, card or bank numbers, ID numbers, or health details in the brain, `TEAM.md`, a teammate or a ledger.
- Invent facts about the business, customer quotes or results.
- Read the contents of private email, client files or sessions to build a profile. Names, summaries and what the owner tells you are enough. (Once the team is running, the owner's pipeline keeper does read their lead and client threads. That's its job, and the owner approved it.)

## Teaching notes (for instructors)

This is a good first build for students who are new to skills. Two moments matter. The first is naming the biggest problem: most owners start with "I want to automate everything", and narrowing to one problem is what makes the first team useful. The second is seeing the pipeline loop run for a week. When every conversation turns into a dated next step without anyone typing it, students get what an AI team is for. Have students defend each teammate against the problem before they build it. After two weeks of use, pair this with a session-review skill that finds what the team keeps getting wrong, and with a visual map of the team so they can see what they've built.
