# Where to look before asking

Read names, descriptions, summaries and anything the owner wrote about themselves. Don't open email bodies, client documents or old session transcripts to build a profile. Leave health, money and ID details out of everything you write.

## Claude Code (you have a shell)

| Source | Where | What to take |
|---|---|---|
| Global instructions | `~/.claude/CLAUDE.md` | Name, pronouns, business, standing rules, preferences |
| Project instructions | `./CLAUDE.md`, `./.claude/CLAUDE.md`, and `CLAUDE.md` in their main project folders under `~/Projects` or `~/code` | What each project is |
| Memory | `~/.claude/projects/*/memory/MEMORY.md` and the files it lists | Facts Claude saved about them: role, tools, preferences, past decisions |
| Existing skills | `~/.claude/skills/*/SKILL.md` (front matter only) | What they've already built. Don't hire a teammate that already exists. |
| Scheduled tasks | `~/.claude/scheduled-tasks/*/SKILL.md` (front matter only) | What already runs on its own |
| Recent work | Session titles only (the desktop app's session list tool if you have it, or the `custom-title` lines in `~/.claude/projects/*/*.jsonl`) | What they actually spend Claude time on. Repeated titles point at teammates to build. |
| Brand | Files named `brand*`, `style*`, `BRAND.md`, `logo.*`, a `brand/` folder, a design system, Tailwind config colors | Colors, fonts, logo, voice |
| Business docs | `README.md`, `about.md`, a business plan, offer or pricing docs in project folders | Offers, prices, audience |
| Website | The URL in any of the above. Read the home and about pages. | How they describe themselves in public |
| Connected tools | The connectors and MCP tools in this session | See `tool-stack.md` |

## Claude.ai or the desktop chat (no shell)

- **Memory:** whatever Claude already remembers about them in this chat. Say what you know and where it came from.
- **Project knowledge and instructions:** if this chat is in a Project, read its files and instructions.
- **Past chats:** if you have a chat search tool, search for their business name and "offer", "pricing", "clients".
- **Connected tools:** the connectors in this chat (see `tool-stack.md`). A read-only search in Drive or Notion for "brand", "about", "offer" or "pricing" often finds the business in one call.
- **Their website:** ask for the URL if you can't find it, and read it.

## What to write in context.md

```
# What I know
- Sells: 1:1 brand photography for wellness coaches, $1,200 per shoot (website, /services)
- Audience: women coaches in the Pacific Northwest (website, about page)
- Voice: warm, plain, a little funny (CLAUDE.md)
- Tools: Notion (connected), Gmail (connected), Google Calendar (connected), Canva (needs connecting)

# What I'm guessing
- Solo, no staff (no team mentioned anywhere)
- Biggest problem may be getting enough new clients (pricing page pushes "book a call")

# What's missing
- The biggest problem, in their words
- Their task board and calendar
- What should run on its own
```
