---
name: plurality-policy-drafting
description: "Draft or review a platform, AI, or social-media governance policy proposal against the four Plurality policy mechanisms: Expression ≠ Amplification, Social Portability, Bridging-Based Ranking Transparency, and Federated Trust & Safety."
---

# Plurality Policy Drafting

## Source

This skill operationalizes the "From Pilots to Policy" section of Audrey Tang's "6-Pack of Care" manifesto (Google DeepMind, Sept 1 2025), which lays out four concrete regulatory mechanisms for moving civic-tech pilots into durable platform/AI governance policy. Use it when someone asks to draft, review, or critique a proposal for platform regulation, content moderation policy, recommender-system rules, or AI governance legislation.

## The four mechanisms

1. **Expression ≠ Amplification**: Regulation should distinguish between a platform hosting speech (which should stay largely unrestricted) and a platform's algorithm amplifying speech (which is a separate, legitimate target for regulation). A policy proposal should regulate recommender/ranking systems — their design, defaults, and incentives — rather than restricting what people are allowed to say. Check any draft policy: does it conflate "this content exists on the platform" with "this content was algorithmically pushed to more people"? If so, flag it and separate the two.

2. **Social Portability**: Users should be able to take their social graph (contacts, follows, relationships) with them between platforms via interoperable protocols, so no single platform can lock users in by holding their network hostage. The manifesto references Utah's Digital Choice Act as a model. Check any draft policy: does it mandate or enable data/graph portability in an interoperable (not just exportable-as-a-file) format?

3. **Bridging-Based Ranking Transparency**: Platforms should be auditable for the "relational health" of their ranking systems. The Belfer Center's dedicated paper on this mechanism (belfercenter.org/publication/bridging-based-ranking) gives it concrete teeth — use its recommendations directly when reviewing or drafting this clause:
   - Require platforms to develop and publish **bridging metrics**: quantified measures of how much a ranking choice divides vs. bridges its audience across group lines.
   - Require those metrics to be integrated into actual product operations (roadmaps, quarterly goals), not just published as a one-off transparency report.
   - Require **democratic oversight**: decisions about what a recommendation system should optimize for should involve the affected user population, not only the platform's internal teams.
   - Push for bridging-based ranking as the **default** ranking mode, with engagement-based or purely chronological ranking as opt-in alternatives, reversing today's typical default.
   - Note the Belfer Center's own caveat: bridging-based ranking is not a silver bullet and needs to be paired with other reforms (e.g. the other three mechanisms here) — don't let a policy proposal treat it as sufficient on its own.
   Check any draft policy: does it require meaningful audit access to ranking behavior, define bridging metrics concretely, and default to bridging-based ranking rather than making it optional?

4. **Federated Trust & Safety**: Moderation should be able to be localized and context-aware rather than centrally dictated by one platform's global policy — the manifesto cites ROOST.tools as an example of deployable, federated moderation infrastructure at the platform level. For the smallest possible scale of "local control," civic.ai has also published **Kami** (civic.ai/kami): a pattern for a single community (a street, a classroom, a charity) to run its own bounded, privacy-first AI steward under a written charter, rather than depending on a platform's centralized moderation. It's a useful concrete example when a policy proposal needs to show what genuine local control looks like below the platform level, not just an argument for it in the abstract. Check any draft policy: does it allow for community- or jurisdiction-level moderation nuance, or does it assume one-size-fits-all rules enforced from a single center?

## Procedure

1. Identify what's being drafted or reviewed (a bill, a platform policy, an internal governance doc) and get the current text or a clear description of intent.
2. Go through the four mechanisms one at a time. For each, state whether the proposal addresses it (yes/partially/no), quote or point to the relevant clause if it exists, and note the gap if it doesn't.
3. For gaps, draft concrete language or a specific recommendation grounded in the reference models mentioned above (Utah Digital Choice Act for portability, the Belfer Center paper for bridging-based ranking, ROOST.tools and Kami for federated moderation/local control) rather than a generic suggestion.
4. Flag any place where the proposal conflates expression and amplification, since that's the most common and highest-stakes mistake this framework is designed to catch.
5. Close with the three most serious objections to your recommendations (anchoring risk: a draft built to support a position only shows the arguments for it). This is the last section of the answer: put any questions or offers of follow-up before it.

## Output format

Present findings as one short section per mechanism (status, evidence, gap, suggested fix), then a summary of the highest-priority change. If drafting from scratch, structure the policy document itself around these four mechanisms as its main sections.

## Further reading

- Bridging-Based Ranking, Belfer Center (concrete metrics and default-reversal recommendation for mechanism 3): belfercenter.org/publication/bridging-based-ranking
- Civic AI / 6-Pack of Care manifesto: civic.ai/manifesto, 6pack.care
- Kami, local bounded-steward pattern (mechanism 4 reference at the smallest scale): civic.ai/kami
- Plurality book and community, broader philosophical and governance source (see also the Gov4Git protocol for a working decentralized-governance example): github.com/pluralitybook/plurality, docs.plurality.net