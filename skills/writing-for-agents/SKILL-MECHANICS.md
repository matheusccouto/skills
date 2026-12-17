# Skill mechanics

Skill-specific rules for frontmatter, invocation choice, and router skills.

## Invocation

Choose between two modes that trade context load against cognitive load:

- Model-invoked skills omit `disable-model-invocation` and carry a trigger-branch `description`.
  The agent, other skills, and the user can invoke them, at the cost of permanent context load.
  Use this mode when the agent or another skill must reach the skill autonomously, or when multiple skills share it as reference.
- User-invoked skills set `disable-model-invocation: true` and carry a one-line human summary with trigger lists stripped.
  Only the user can invoke them, paying zero context load and spending human cognitive load.

Place reference shared by two user-invoked skills in a plain external file outside the skill system, because neither skill can invoke the other.

## Splitting by invocation

Split off a model-invoked skill only when it has a distinct leading trigger word you use in prompts, or when another skill must invoke it.

## Router skills

When user-invoked skills outgrow what you can remember, add one user-invoked router skill listing each skill and when to pick it.
The router can only hint, because only the human can invoke user-invoked skills.
