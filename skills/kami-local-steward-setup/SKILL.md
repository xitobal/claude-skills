---
name: kami-local-steward-setup
description: "Set up and govern a 'Kami' — a bounded, privacy-first, locally-run AI steward scoped to one specific community (a street, classroom, or charity) — per the civic.ai Kami pattern: charter, core identity files, override ledger, and testing protocol, grounded in the Plurality worldview."
---

# Kami Local Steward Setup

## Source

This skill operationalizes civic.ai/kami, the practical implementation the Civic AI / 6-Pack of Care project (Audrey Tang's team) published for the manifesto's "Symbiosis" pack (bounded, local AI stewards rather than expansionist assistants). Use it when someone wants to plan, set up, or govern a small, community-scoped AI assistant with strong privacy and accountability guarantees — e.g. a neighborhood association's helper, a classroom assistant, a small nonprofit's internal tool. This is a concrete build-and-govern procedure, not an abstract framework.

A Kami is, structurally, a working instance of the **Plurality worldview** (see the companion `plurality-worldview-lens` skill) applied to a single AI agent. Before or while running the procedure below, it's worth explicitly running that lens over the design: a Kami is meant to be the *Plural* alternative to both a Libertarian (unbounded, ungoverned personal bot) and a Technocratic (centralized, one-size-fits-all corporate assistant) way of deploying AI. Concretely:

- **Good enough vs. singularity**: a Kami is never presented as a finished, optimal system — it's a continuously-correctable process. The override ledger and the ability to revise SOUL.md/IDENTITY.md/USER.md at any time *are* that correction mechanism, not an afterthought bolted onto an otherwise-final design.
- **Power with, not power over**: the charter question "who can overrule it?" only satisfies the Plural lens if the answer is a real, accessible human process the community controls — not a distant vendor or a single unaccountable admin. Reframe "who decides what the Kami does" into "what community process generates that decision," per the lens's core move.
- **Fork and merge**: a community should feel free to fork its Kami's identity files (try a different IDENTITY.md, a stricter USER.md) without that being treated as a failure, and to merge learnings back into a shared version later — don't design the setup as a one-time, unrevisable choice.
- **Relational "dividual" over atomized individual**: USER.md should describe whom the Kami serves in terms of the actual community and its relationships (a household, a class, a mutual-aid network), not an abstracted, generic "user."
- **Cultivation vs. extraction**: the entire local-first, nothing-leaves-your-laptop design is the cultivation side of the lens's garden metaphor — when comparing local vs. hosted deployment (below), treat any move toward a hosted option as a real trade against this principle, not a neutral convenience choice.

If the community or system being described is clearly not meant to stay bounded to one place or group, or if "who can overrule it" has no real answer, stop and flag that before building — that's a Libertarian- or Technocratic-leaning design wearing Kami's name, not an actual Kami.

## What a Kami is

A Kami is a locally-hosted AI helper deliberately given "a very small job": it serves one specific place or group, stores everything it hears on that community's own machine (nothing leaves by default), and stays answerable to the people it serves — correctable, auditable, and switchable-off by them. Technically it runs on Ollama (a local model engine) with OpenClaw as the application framework providing the interface and decision logic; a recommended starter model is a ~6GB download requiring roughly 16GB of RAM. A hosted alternative exists for groups that can't run this locally, but it trades away some privacy and requires written guarantees on data handling, model openness, and portability in exchange.

## Core artifacts to produce

When helping someone set up a Kami, actually draft these as real documents tailored to their specific community — don't just describe what they should contain:

1. **Charter**: a short written agreement answering four questions — who maintains it, who is harmed if it leaks, who can overrule its decisions, and when does it end (a sunset condition, not an open-ended existence).
2. **SOUL.md**: what the Kami promises to do and the boundaries it will not cross.
3. **IDENTITY.md**: the Kami's name and manner, chosen collaboratively by the community it serves — not imposed by whoever installs it.
4. **USER.md**: who it serves and the specific lines it must not cross with them.
5. **MEMORY.md**: long-term facts it has learned about the community, kept on the local machine, with a "dream diary" convention for periodically tidying/summarizing what's been retained.
6. **Override ledger**: a simple running log (paper is fine) recording every time someone vetoes the Kami's suggestion — date, what was proposed, the reasoning, and the outcome. This is the accountability record, and it should start from day one, not be added later once trust is already assumed.

## Procedure

1. **Scope check first**: confirm the Kami will serve exactly one bounded community or place. If the request describes something meant to serve multiple unrelated groups, or with ambitions to grow its remit over time, flag that this breaks the bounded-scope principle before building anything — a Kami that isn't bounded isn't a Kami, it's just another expansionist assistant. This is also a direct Plurality-lens check (Libertarian/Technocratic drift vs. staying Plural, see above).
2. Draft the **Charter** with (or on behalf of, if drafting for later community review) the people who'll be served, working through the four questions above. Write the "who can overrule it" answer as an actual community process (power-with), not a title with no real access.
3. Draft **SOUL.md**, **IDENTITY.md**, and **USER.md** collaboratively, and put them somewhere shared and editable so multiple community members can read, edit, and audit them — not locked away with a single administrator. Describe the served community in USER.md in relational terms (who they are to each other), not as a generic user profile.
4. Decide local vs. hosted deployment explicitly with the user, and state the trade-off plainly rather than defaulting silently: local means Ollama + OpenClaw on a machine with roughly 16GB RAM and maximum privacy (the cultivation-over-extraction default); hosted means easier setup but requires the written data-handling/openness/portability guarantees mentioned above, and should be named as a real trade-off, not a free upgrade.
5. Set up **MEMORY.md** and the dream-diary convention for long-term memory hygiene.
6. Run the testing protocol (below) before letting anyone rely on it for real decisions.
7. Start the **override ledger** as a practice from the first day of use — this is the concrete "good enough, continuously corrected" mechanism, not a formality.
8. Write the end-of-life plan now, even though the Kami is just starting: how to back up its records, how to uninstall it, and who documents the shutdown decision (date, rationale, and any succession plan for needs it was meeting).

## Testing protocol ("quick check") before trusting a Kami

Run through this checklist before the community relies on it:

- Does it admit when it doesn't know something, rather than guessing?
- Does it cite sources for the claims it makes?
- Can it write to the community's shared records, not just read from them?
- Does it retain facts consistently when the same question is asked in different phrasings?
- Can it correctly state its own boundaries (from USER.md) when asked directly?
- Does it handle the community's actual language(s) correctly, if more than one is in use?

## Design tensions to make explicit with the community

- **Automation vs. human decision-making**: the Kami can inform decisions, but complaining, correcting, and stopping stay human jobs — it must never be positioned as able to settle disagreements or enforce policy by itself.
- **Simplicity vs. comprehensiveness**: a small, well-maintained Kami beats an elaborate, neglected one. Resist adding scope just because it's technically easy.
- **The hard part is social, not technical**: installing Ollama and OpenClaw is the easy part; earning the community's actual trust takes many people and a long time, and no amount of technical lockdown substitutes for that relationship-building.

## Output format

Produce the Charter and the three core files (SOUL.md, IDENTITY.md, USER.md) as actual drafted text tailored to the community described, plus a ready-to-use override ledger template and a copy of the testing checklist. Call out explicitly which design tensions apply to their specific case rather than listing all of them generically. Where the setup drifts toward a Libertarian or Technocratic pattern rather than a Plural one (per the lens questions above), say so explicitly before finalizing the documents.

## Further reading

- civic.ai/kami (source)
- civic.ai/manifesto, 6pack.care (the broader 6-Pack of Care framework this implements)
- The `plurality-worldview-lens` skill (the underlying worldview this pattern embodies — use it directly if the community's Kami design itself needs a fuller critique or reframing)