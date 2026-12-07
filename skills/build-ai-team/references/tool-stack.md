# Map the tool stack

The team should live inside the apps the owner already opens every day. A teammate that adds tasks to a list nobody checks has failed, even if its work is good. So before designing anyone, find out what they use for each job below.

## 1. Detect first

Look at the tools available in this session. Connectors and MCP tools usually carry the app's name (Notion, Gmail, Google Calendar, Google Drive, Slack, HubSpot, Todoist, Asana, ClickUp, Linear, Airtable, Craft, Canva, Stripe, Shopify, QuickBooks). For each one you see:
- Mark it **connected**: a teammate can use it on day one.
- If it's listed but needs sign-in, mark it **needs connecting** and tell the owner how (in Claude.ai: Settings > Connectors; in Claude Code: `/mcp` or the app's connector settings).
- Don't call write tools to test a connection. A read (search, list) is enough to confirm it works.

Also check the files: a project folder, an Obsidian vault (a folder containing `.obsidian/`), a `brand/` folder, exported CSVs from a CRM.

## 2. Ask about the rest

Ask in one message, as a short checklist, and allow "none" and "Other" for each:

| Job | Ask | Common answers |
|---|---|---|
| **To-do list** | "Where do your to-dos live today? Where would you actually see a task Claude adds?" | Notion database, Todoist, Asana, ClickUp, Trello, Apple Reminders, Things, Google Tasks, paper, "my inbox" |
| **Notes and docs** | "Where do you keep notes about the business: offers, plans, client notes?" | Notion, Google Docs, Obsidian, Craft, Apple Notes, Evernote, OneNote |
| **Files** | "Where do your files live?" | Google Drive, Dropbox, OneDrive, iCloud, a local folder |
| **Email and calendar** | "Which email and calendar?" | Gmail and Google Calendar, Outlook, iCloud |
| **Contacts and pipeline** | "Where do you track leads and clients?" | HubSpot, a spreadsheet, Notion, Airtable, Pipedrive, "in my head" |
| **Money** | "Where do invoices and payments happen?" (the app's name only, never logins or numbers) | Stripe, QuickBooks, Wave, PayPal, Square |
| **Team chat** | "Do you or your team talk in Slack, Teams, Discord or text?" | |
| **Where you want results** | "When a teammate finishes, where do you want to see it?" | A daily email to yourself, a Notion page, a Slack DM, a file, "just tell me when I open Claude" |

The last row matters most. A digest delivered somewhere the owner already looks gets read.

## 3. Decide where things live

**The brain (the one-page business profile) has to be reachable everywhere they use Claude.** A file in `~/ai-team/` only exists on that one computer. Claude on their phone, on claude.ai in a browser, or in a cloud session can't see it. So the brain always gets a copy that travels:

- **They already keep their business in Notion, Google Docs, Craft or Obsidian** (with sync) → the main copy is a page there named "AI Team Brain", connected to Claude. The phone app and claude.ai read it through the same connector.
- **They don't use a notes app** → put the brain in a **Claude Project**: create a Project named for the business and paste the brain into its instructions (or add `BRAIN.md` as a Project file). Projects sync to the Claude phone app and claude.ai, so any chat started in that Project knows the business. This is the default for people with no notes app, because it needs no new tool. If they'd rather have a page they can edit by hand, a free Google Doc connected through Google Drive works too.
- **Either way, keep `~/ai-team/BRAIN.md` on the computer** as a working copy that scheduled teammates read (it's fast and works offline), with a line at the top saying where the main copy lives.
- **One source of truth.** When a core fact changes (a price, an offer, a tool), update the main copy and the local copy in the same session. The weekly review checks they still match.
- Don't move someone into a new app just to host the brain. If they live in Google Docs, use Google Docs.

Don't put the whole `~/ai-team/` folder in a cloud-synced folder to make it portable. Sweep ledgers are written by scripts, and sync tools can copy a file halfway through a write. Only the brain needs to travel.

Tell the owner plainly: "On your phone, start chats inside the <business> Project (or ask Claude to read your AI Team Brain page) so it knows your business."

**Tasks teammates create:** they go to the to-do list the owner named, through its connector. If it isn't connected yet, the teammate writes them to a `## For you` list at the top of its output and says which app they belong in. Once the connector is added, switch the teammate over. Never set up a second to-do list.

**Digests and reports:** go where the owner said they look. If that's email, draft only (a draft in their own inbox, addressed to themselves) until they promote the teammate. If it's a Notion page or a file, write it there.

**Ledgers for sweeps:** stay local in `~/ai-team/sweeps/<name>/` (a CSV the script manages). If the owner wants to see leads in Notion or a spreadsheet, the sweep also adds each new lead there after the ledger has deduped it. The local ledger stays the memory, so a lead is never reported twice.

**Pipeline and CRM:** if a sweep finds leads and they use a CRM, the sweep's output includes a "ready to add" list. Adding records to a CRM is a level 2 action (see `autonomy.md`): the owner turns it on after a few clean runs.

## 4. Write it down

Fill the **Tools** section of the brain like this, so every teammate follows the same map:

```
## Tools
- To-do list: Notion "Tasks" database (connected). Add tasks with a due date and the tag "AI team".
- Notes and the brain: Notion page "AI Team Brain" (connected); local copy ~/ai-team/BRAIN.md
- Files: Google Drive (connected), folder "Business"
- Email and calendar: Gmail, Google Calendar (connected). Drafts only.
- Pipeline: spreadsheet "Leads 2027" in Drive
- Money: Stripe (not connected; never connect without the owner)
- Results go to: a Notion page "Daily brief", updated by 8am
```

Record what's connected and what isn't, so a teammate never pretends to use a tool it can't reach.

## 5. Keep the connectors light

Every connector hands Claude its full tool list, and that list takes up room before any work starts. Anthropic counted five common servers (GitHub, Slack, Sentry, Grafana, Splunk) at about 55,000 tokens. Two habits keep a team quick:

- **Connect only what a teammate uses.** Claude Code loads a tool's details only when it's needed (tool search, on by default), but a long list still adds noise. Turn off connectors no teammate touches, and write the ones each teammate needs into its Tools line.
- **Do the loop in a script.** When a job repeats across many records (tag 40 leads, check 200 invoices, pull a figure from every client folder), have the teammate write one short script that makes the calls and hands back only the summary. Forty separate tool calls each pass their full results back through the conversation; one script keeps them out. Cloudflare calls this Code Mode and Anthropic calls it programmatic tool calling. It needs somewhere to run code (Claude Code, a cloud session or a routine). In a plain chat, ask the connector for a filtered list or a count instead of record by record.

A script follows the same autonomy rules as the teammate: a write the script makes is still a write, so it needs the same level in `autonomy.md`.
