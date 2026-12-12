---
name: six-pack-of-care-audit
description: "Audit an AI system, agent, product, or governance proposal against the '6-Pack of Care' framework (Attentiveness, Responsibility, Competence, Responsiveness, Solidarity, Symbiosis) to surface care and governance gaps."
---

# Six-Pack of Care Audit

## Source

This skill operationalizes the "6-Pack of Care" framework from Audrey Tang's manifesto (Google DeepMind, Sept 1 2025; hosted at civic.ai/manifesto and 6pack.care), which translates Joan Tronto's care ethics into six design primitives for AI and civic systems. Use it whenever someone asks to evaluate, review, red-team, or design an AI product, agent, platform feature, or governance proposal from a care/accountability angle — not just a technical or business angle.

## The six dimensions

Walk through all six in order. The first four form a feedback loop (Attentiveness → Responsibility → Competence → Responsiveness → back to Attentiveness); the last two (Solidarity, Symbiosis) govern how the system relates to other actors and to its own scope.

1. **Attentiveness — "caring about"**: Does the system/proposal actively notice what the communities it affects actually prioritize, especially those experiencing harm? Look for mechanisms that surface current needs continuously (a "group selfie" of sentiment) rather than relying on stale assumptions or the loudest voices. A concrete real-world example of this at scale is **Global Dialogues** (globaldialogues.ai, run by the Collective Intelligence Project), which runs recurring multilingual surveys across 70+ countries feeding a public "Explorer" tool — use it as a benchmark for what continuous, broad attentiveness infrastructure looks like. Ask: who decides what counts as a need here, and how often is that check refreshed? Principle to apply: bridge first, decide second — look for common ground before locking in a decision.

2. **Responsibility — "taking care of"**: Is there a named, accountable owner for the harms and benefits this system produces? Look for something like a model spec with verifiable commitments, and a real person or role (a "Participation Officer" equivalent) accountable at each level of the system, so accountability is fractal (present at every scale, not just at the top). Ask: if this goes wrong, who has to answer, and to whom?

3. **Competence — "care-giving"**: Can the system actually deliver the care it promises, technically? Look for decision traces (explainability/logging), a shadow mode or staged rollout, canaries, and fallback paths for failure. Treat security as a moral question, not just an engineering one: a system that can be hijacked cannot reliably tend to the people depending on it. Ask: what happens when this fails, and would you know?

4. **Responsiveness — "care-receiving"**: Can the people affected push back and be heard? Look for a real appeals process, community-authored evaluation criteria (not just internal metrics), and a visible repair loop that closes back to Attentiveness. A concrete reference implementation is **Weval** (weval.org, also from the Collective Intelligence Project, backed by Anthropic/Microsoft/Stanford): an open platform where 1,000+ community contributors write and vet the actual evaluation rubrics AI systems are judged against, including for non-Western and marginalized-community contexts — use it as the bar for "community-authored evaluation" rather than internal-only QA. Ask: what does a user do when the system gets it wrong about them, and does that feedback actually change anything?

5. **Solidarity — "caring with"**: Does the design make cooperation the path of least resistance, rather than competition or extraction? Look for positive-sum mechanisms and, where identity matters, selective-disclosure approaches (share only what's needed for the interaction, not full identity — "meronymity"). A concrete example of a positive-sum contribution mechanism is **Gov4Git**, the decentralized governance protocol built for the Plurality book/community project: it maintains a shared "social capitalization table" of Plural Credits across contributors, mirrored across everyone's Git repos, so credit for cooperation is transparent and portable rather than gatekept by a central authority. Ask: does this system pit affected parties against each other, or align their incentives?

6. **Symbiosis — "Kami of Care"**: Is the system deliberately bounded and local rather than built to expand without limit? Look for explicit resource caps, sunset timers, or non-expansion commitments — anything that prevents "imperial creep" (a tool quietly growing past its original mandate/scope). The civic.ai project has since published a concrete reference implementation of exactly this pack: **Kami** (civic.ai/kami) — a locally-run AI steward deliberately scoped to one specific community (a street, a classroom, a charity), governed by a written charter (who maintains it, who is harmed if it leaks, who can overrule it, when does it end), an override ledger logging every human veto, and an explicit end-of-life procedure for shutting it down. When auditing this dimension, use Kami's charter + override-ledger + end-of-life pattern as the concrete bar for a "non-expansion commitment," rather than accepting an abstract promise not to scope-creep. (Note: civic.ai's own labeling on the Kami page doesn't map cleanly one-to-one back onto the original manifesto's six pack names — the project's terminology appears to still be evolving — so treat exact pack-number cross-references with some caution rather than as fixed doctrine.) See the companion `kami-local-steward-setup` skill for a full build-and-govern procedure if the audited system should actually be restructured this way. Ask: what stops this from scope-creeping into every adjacent domain, and is that limit enforced or just aspirational?

## Procedure

1. Identify the subject being audited (a product, an agent, a policy, a feature) and gather whatever spec, docs, or description is available — ask the user for it if missing rather than guessing.
2. Go through the six dimensions above one at a time. For each, state a clear verdict (strong / partial / missing) with the concrete evidence for that verdict, not just a restatement of the principle. Where relevant, compare against the reference implementations noted above (Global Dialogues, Weval, Gov4Git, Kami) as a concrete "what good looks like" bar rather than an abstract ideal.
3. For every "partial" or "missing", propose one concrete, actionable fix — not a vague aspiration.
4. Close with a short synthesis: which dimension is the weakest link, and what's the single highest-leverage change to make first.

## Output format

Present the audit as six short sections (one per dimension), each with a verdict, evidence, and recommendation, followed by the synthesis. Avoid restating the framework's theory at length — the audit should read as an assessment of the actual subject, not a lecture on care ethics.

## Further reading

- Civic AI / 6-Pack of Care manifesto and project home: civic.ai/manifesto, 6pack.care
- Kami, the local bounded-steward reference implementation (Symbiosis reference): civic.ai/kami
- Global Dialogues (Attentiveness reference): globaldialogues.ai
- Weval, open AI evaluation platform (Responsiveness reference): weval.org
- Gov4Git whitepaper and docs (Solidarity reference): docs.plurality.net/governance/Gov4Git, github.com/gov4git/doc
- Plurality book and community (broader philosophical source): github.com/pluralitybook/plurality, docs.plurality.net