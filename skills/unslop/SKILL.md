---
name: unslop
description: Cut AI tells from any writing.
disable-model-invocation: true
metadata:
  upstream: https://github.com/cursor/plugins/tree/2f87c854fe3e2fcda44ca86b46ede35aad3c46b7/pstack/skills/unslop
---

# Unslop

Scan for these AI patterns, then rewrite while keeping meaning and intended tone.
Rule numbers are stable IDs that other skills cite; a removed rule leaves a gap.

3. Cut trailing "-ing" phrases adding no fact ("highlighting...", "ensuring...").
5. Cut vague attributions ("experts believe"); name the source or delete.
7. Cut AI vocabulary: additionally, crucial, delve, enhance, foster, landscape, pivotal, showcase, testament, underscore, vibrant.
8. Say "is" or "has", not "serves as", "stands as", "boasts", or "features".
9. State the point directly, not "not just X, but Y".
10. Don't force ideas into threes.
11. Use one name per thing and repeat it.
12. Use "from X to Y" only on a real scale.
13. Replace em dashes, en dashes, hyphens used as dashes, and parentheses in their place with periods or commas.
14. Use colons only before lists or examples, never mid-sentence as a connector.
15. Don't bold every proper noun or acronym.
16. Cut bold colon labels restating their line ("**Performance:** Performance improved..."); bold period lead-ins that add new detail are fine.
17. Use sentence case headings.
18. Omit decorative emojis.
19. Use straight quotes.
20. Cut chatbot phrases ("I hope this helps!", "Let me know if...").
22. Cut praise or agreement openers; respond directly.
23. Cut filler ("in order to" becomes "to"; delete "it is important to note that").
24. Use at most one hedge: "may".
25. Replace generic conclusions with specific plans or facts.
26. Replace abstract metaphor nouns with concrete words: substrate, wedge, vector, nexus, primitive, harness, surface, scaffolding, paradigm, ratchet, north star, flywheel.
27. State mechanism or numbers, not feel; cut sentences that fit another project unchanged.
28. Keep one idea per sentence; split sentences requiring a reread.
29. Use active voice; name the actor unless unknown or irrelevant.
30. Cut adverbs or use a stronger verb. Give the number.
31. Use the plain word: "use", not "utilize" or "leverage".
32. Use literal phrases over metaphors, aphorisms, personified code, or figurative verbs when a literal phrase exists.
33. Write whole sentences with articles and verbs; spell out arrows and abbreviations.
