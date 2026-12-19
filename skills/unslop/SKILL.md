---
name: unslop
description: Cut AI tells from any writing.
disable-model-invocation: true
metadata:
  upstream: https://github.com/cursor/plugins/tree/2f87c854fe3e2fcda44ca86b46ede35aad3c46b7/pstack/skills/unslop
---

# Unslop

Scan for these AI patterns, then rewrite while keeping meaning and intended tone.

- Cut trailing "-ing" phrases adding no fact ("highlighting...", "ensuring...").
- Cut vague attributions ("experts believe"); name the source or delete.
- Cut AI vocabulary: additionally, crucial, delve, enhance, foster, landscape, pivotal, showcase, testament, underscore, vibrant.
- Say "is" or "has", not "serves as", "stands as", "boasts", or "features".
- State the point directly, not "not just X, but Y".
- Don't force ideas into threes.
- Use one name per thing and repeat it.
- Use "from X to Y" only on a real scale.
- Replace em dashes, en dashes, hyphens used as dashes, and parentheses in their place with periods or commas.
- Use colons only before lists or examples, never mid-sentence as a connector.
- Don't bold every proper noun or acronym.
- Cut bold colon labels restating their line ("**Performance:** Performance improved..."); bold period lead-ins that add new detail are fine.
- Use sentence case headings.
- Omit decorative emojis.
- Use straight quotes.
- Cut chatbot phrases ("I hope this helps!", "Let me know if...").
- Cut praise or agreement openers; respond directly.
- Cut filler ("in order to" becomes "to"; delete "it is important to note that").
- Use at most one hedge: "may".
- Replace generic conclusions with specific plans or facts.
- Replace abstract metaphor nouns with concrete words: substrate, wedge, vector, nexus, primitive, harness, surface, scaffolding, paradigm, ratchet, north star, flywheel.
- State mechanism or numbers, not feel; cut sentences that fit another project unchanged.
- Keep one idea per sentence; split sentences requiring a reread.
- Use active voice; name the actor unless unknown or irrelevant.
- Cut adverbs or use a stronger verb. Give the number.
- Use the plain word: "use", not "utilize" or "leverage".
- Use literal phrases over metaphors, aphorisms, personified code, or figurative verbs when a literal phrase exists.
- Write whole sentences with articles and verbs; spell out arrows and abbreviations.
