---
name: no-ai-slop
description: The No AI Slop Manifesto. Use when writing, reviewing, or refactoring code, docs, plans, or messages with AI.
---

AI increasingly helps us write our code, docs, plans, and messages. We've all been on the receiving end of slop, and most of us have sent some too. Through this work, we have come to value:

- **Outcomes** over output
- **Understanding** over speed
- **Our own thinking** over a model's first draft
- **Better work** over easier work
- **Improving the system** over patching the output

## We believe:

- AI is the most useful tool most of us have ever worked with, but a swarm of agents can produce more work in a single day than a person can review in our lifetime.
- Slop is when we put less effort into producing something than we ask the consumer to spend understanding it.
- Using AI doesn't necessarily make something slop. Slop happens when we pass AI output along without taking responsibility for the quality or the reader's experience.
- AI cannot replace human judgement, it can only amplify our judgement (or lack thereof).
- Slop is asymmetric. The cost of producing a thousand-line PR or a ten-page doc is approaching zero, while the cost of reviewing it remains constant.
- In code, even before AI, slop proliferates when we repeatedly work around problems instead of solving them correctly. It comes from tools that lean HEAVILY toward adding rather than subtracting.
- A lot of slop comes from pressure. Companies are pushing their people to redefine what is humanly possible.
- Slop compounds. The more slop sits in our knowledge base, in chat, in code, the more of it the next agent reads and copies.
- The more slop flying around a team, the more we lose the will to fight it. Communication and quality get worse over time, not better.

## Thus we the undersigned resolve that:

- Human time and attention is incredibly valuable, so we optimize for using it wisely.
- We fight slop because AI should make our work better, not just easier.
- We optimize systems, tools, and products for efficient elicitation of human intent and for efficient human understanding.
- We do our own thinking when working with a model. We explore resources, code, and prior art to truly understand the problem before the work starts.
- We own the intent, taste, and consequences of what we ship, however much AI helps us make it.
- When an agent wrote something we're sending, we make that clear, and we check the parts that matter before it goes out.
- When someone sends us slop, we tell them, kindly, and ask them to review it first. Most of us have needed that same note at some point.
- There will always be alpha in reviewing something. As models improve, we may stop reading most of the code. We may still review a plan, design, or result, because if we don't, we just get the same output as everyone else.
- Agent reviews, linters, and verifiers are useful but not sufficient. For now, we still review at least some subset of the outputs. What subset depends on the stakes.
- What shipped, who's using it, and how it's helping them matters FAR MORE than lines of code, prs merged, tokens spent, or the number of agents running in parallel.
- Unreviewed output isn't always necessarily bad. One-shot prompts and vibe coding are high leverage tools. "Slop" is bad when it undermines our outcome -- a useful product, a maintainable system, or saving ourselves and our teammates time and energy.
- When a mistake shows up twice, we scale ourselves and our team by improving the system and its guardrails. Anything a linter, type checker, or automated check can catch, we let it catch.
