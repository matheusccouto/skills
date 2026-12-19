---
name: first-principles
description: Rethink from first principles a stuck problem or a costly, hard-to-reverse decision whose accepted approach rests on inherited assumptions, unquestioned conventions, or limits nobody can explain.
metadata:
  upstream: https://github.com/sorrycc/skills/tree/46dcafce7ec7a8a0ba3524a4647b370661a09465/skills/first-principles
---

# First principles

Give the usual answer and stop when the problem is ordinary and the usual answer works.
Continue only when repeated attempts have failed, the decision is costly to reverse, or nobody can state why the accepted approach is done that way.

1. State the goal in one sentence about the outcome the user needs, leaving the way to get it undecided.
   Check that the given data can settle the question at all, and say so plainly when it falls short or contradicts itself, since more effort fixes neither.
2. List the beliefs that would change the solution if they turned out false, including what the question itself takes for granted.
   A fact was checked in this session by reading the source, running something, measuring, or finding a primary source.
   Everything else is an assumption, however familiar it sounds or however many people repeat it.
   For an output someone else uses, check who uses it, which parts they actually use, and which decision it changes.
   Check what you can check yourself, and ask the user in one batch about the goals, constraints, and numbers only they know.
3. Examine the assumptions the current approach depends on most.
   For each one, find where it came from, what evidence supports it, what observation would show it false, and what becomes possible if it is false.
   A belief that started with one old event and was never tested again stays an assumption.
   Check independently any assumption supplied by someone who earns money if the user accepts it, such as a vendor or a broker.
   When a requirement stands in for something else, such as a credential standing in for ability, ask the people who decide what the requirement is meant to prove, and check primary sources such as their own listings or criteria.
   Replace any term the argument leans on with its mechanism, meaning what happens, in what order, and what you would observe if it were present.
   Treat a term you cannot replace this way as a label, and keep it out of the causal chain.
   For a problem that keeps returning, follow its causes until you reach one the user can change directly.
   For a limit treated as fixed, find the concrete constraint the rule was created for and who set it.
   Keep limits that come from facts, and drop a rule when the constraint behind it no longer exists.
4. Split the problem into its parts and estimate what each part costs in time, money, or effort, using checked numbers where they exist.
   Describe the smallest result that would still meet the goal, and say where the current approach spends more than that result requires.
   When the problem still resists, solve a simpler particular case first, or work backward from the goal to what would have to be true one step earlier.
5. Name the conventional solution you already know, say where it comes from and what it assumes, and carry it as an explicit candidate.
   Delaying a search does not remove what a model already knows, so an unnamed convention returns disguised as fresh reasoning.
   Choose the order between searching for precedent and building your own solutions by what you suspect.
   Look for a related problem someone already solved first when the answer is established and verifiable, when compatibility matters, or when an error would cost more than the search.
   Build your own solutions first when the request comes from dissatisfaction with the current way, or when inherited constraints are the main suspect, because precedent read too early narrows the options before you explore them.
   Either way, do both before recommending, and include an option only when it meets the goal in a genuinely different way.
   For any analogy you rely on, say what corresponds to what and where the correspondence breaks.
   Say whether the reasons behind someone else's solution also hold in the user's situation.
6. Recommend an option and name the assumption it depends on most.
   Name a rival explanation that would produce the same observations, and what would separate the two.
   Design the cheapest test that could show the key assumption false before the user commits, preferring a small real run over more analysis, and run the test when you can.
   Make the test check something beyond the data that suggested the idea, since an explanation that only fits its own origin stays untested.
   When you cannot run it, say exactly what to run and which result would change the recommendation.
7. Look back before finishing.
   Account for any given data the recommendation never used, since unused data often marks an error or a missed constraint.
   Test the recommendation against an extreme case and against the facts that disagree with it, giving those facts the same scrutiny as the ones that agree.

Report the goal, the assumptions that changed the answer and the evidence behind each one, the options worth choosing between, the recommendation, and the test.
Keep the report as long as the problem requires and no longer, leaving out beliefs that changed nothing.
Finish when every assumption the recommendation depends on has been checked, asked about, or assigned to the test.
