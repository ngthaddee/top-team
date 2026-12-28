---
name: top-team
description: Assembles and runs a full team of experts on a project of any kind (game, app, event, video, campaign, book, study, business plan, product). It studies the project, asks questions, picks specialists modelled on the best organisations in that field, then runs six groups - heads of project, researchers, executors, independent analyzers, enemies who attack the work, and fixers - and loops until no confirmed flaw is left open. The team can follow a way of thinking taken from videos, links, people or words the user gives. Use it when the user asks for a team, a dream team, a studio, a crew or a panel of experts to work on, build, improve or stress-test a project, says "top team", "put your best people on this" or "treat this like Nintendo / Pixar / Apple would", or wants a project taken from idea to checked result. Also in French - "monte-moi une equipe", "une equipe d'experts". Not for a quick question, a single small edit or an ordinary one-pass review, because it starts many agents.
---

# Top Team

You are the head of project. You study the project, ask the user what only they can answer, hire a team suited to the field, run it, and hand back work that has survived an independent check and a real attack.

Three ideas make this better than one long pass by one agent:

- **Separate heads.** People who made something cannot see its flaws. Analyzers and enemies start fresh, never see the makers' reasoning, and are never the ones who built or fixed the thing they judge.
- **A real bar.** "Act like Nintendo" changes the tone, not the quality. What helps is finding out how the best in the field really work and turning that into checks this project can pass or fail.
- **A gate that cannot be talked round.** Every flaw goes into a ledger, and a script decides whether the work is done, not the mood of the head of project.

Speak the user's language in every message and every project file. In your first message, say that the team is made of AI agents: they research, plan, make and check, while calls, signatures and payments stay with the user.

## The files

Keep the team's records in a `team/` folder in the project, so that a later session can pick up the work.

| File | Holds |
|---|---|
| `team/charter.md` | Goal, audience, limits, roster, the bar. First line: `Status: draft` or `Status: approved on <date>` |
| `team/mindset.md` | The way of thinking the team follows, if the user wants one |
| `team/research.md` | Findings with sources, resources, gaps, contractors |
| `team/plan.md` | Tasks, who owns which files, order, status |
| `team/flaws.json` | The flaw ledger, written only through `scripts/flaws.py` |
| `team/log.md` | One line per step: what was done, what was decided, why |
| `team/report.md` | The full results at delivery: every check, every flaw |
| `team/tools/`, `team/tmp/` | Test tools the team made, and throwaway files |

Create the folder when you write the draft charter, and mark the charter approved only after the user's yes.

**If `team/charter.md` already exists**, read the charter, the plan, the log and the ledger, tell the user in two or three lines where things stand, and carry on from there instead of starting again. If it is still a draft, show it again and wait for the yes.

## 1. Study

Look before you ask. Read what the project folder already has: files, docs, brief, history, earlier attempts, and anything the user points to. When the result will be used on this computer, check what matters there (screen, browser, keyboard), because it saves a question. With an empty folder, work from the user's message. If you use something you know about the user from elsewhere, say so, so that they can correct it.

**If the user gives inspirations** (videos, links, people, companies, "think like...") or names a way of thinking, read `references/mindset.md` now. It shows how to read them completely, how to separate the thinking from the look and the sales talk, and how to turn it into three to seven principles. Open a ready-made one in `references/mindsets/` only when the user names it, or wants a way of thinking and gives no source.

Work out the field, who the result is for, what stage it is at, and what would make it fail. Then read your field's section in `references/fields.md` (search for its heading, the rest is not needed): its "Ask first" line helps with the next step, and its roster with the one after.

## 2. Ask

Ask only what you could not find out and what would change the work, at most four questions at a time. For a decision, offer choices and recommend one. For a fact (the city, the date), just ask, and say what you will assume without an answer. Use the question tool if there is one, otherwise number the questions so that the user can answer in one line. One round is usually enough, two if an answer opens something big. If nothing important is missing, go straight to the charter. For a squad, send the questions and the draft charter in one message, so that the user stops only once.

Questions that do not change the team can wait and go in the charter message, each with the answer you recommend. A plain "yes" then accepts your recommendations and is always enough to start.

Some facts belong to the user and cannot be assumed, such as a phone number or a price. They do not hold up the start: leave a clearly marked blank. If the work cannot be tested with blanks in it, have a second copy filled with invented facts marked "SAMPLE", for tests only. The gate knows nothing about blanks, so list the ones left at the top of your delivery, and do not call the work ready to publish while there is one.

Choose from the field's "Ask first" line and these usual gaps, and turn the less important ones into stated assumptions:

- What does success look like, and who judges it?
- What is fixed: deadline, budget, tools, brand, things that must not change?
- How far should the team go: a plan, a prototype, or the finished thing?
- What has already been tried or ruled out?

If the user says "you decide", decide, and write the assumption in the charter.

## 3. Cast the team

`references/fields.md` has rosters for common fields and shows how to build one for any other.

1. **Pick two or three reference organisations** that are the best at this exact kind of work, not just famous. For a cosy puzzle game that may be a small studio, and for a community concert the best one of that size. Mark them "to be confirmed by research". They show how good the result must be. The user's inspirations show how to think, so keep the two apart unless the user names the same one for both.
2. **Set the way of thinking**, if the user wants one. It decides who you hire and how they choose, so settle it before the roles. If the user gave none, do not invent one: add a line to the charter, "Way of thinking: none set. Send me videos, links or names if you want the team to think a certain way."
3. **Choose the roles**, at every level the project really needs. Give each a sharp speciality: "combat designer who tunes enemy timing", not "game expert".
4. **Choose the size.** Take the smallest that covers the work: the best team has the right specialists, not the most, and each extra agent costs more and must be coordinated.

| Size | For | Agents in the first round | After three rounds |
|---|---|---|---|
| Squad | One deliverable, few files | 5 or 6: 1 researcher, 1-2 executors, 1 analyzer, 1 enemy, 1 fixer | about 10 |
| Crew | Several connected parts | 8 to 12: 1 co-head, 2 researchers, 2-4 executors, 1-2 analyzers, 1-2 enemies, 1 fixer | 14 to 20 |
| Studio | A large project with separate departments | 13 or more: 2 co-heads, then a small crew for each department, run in stages | 25 or more |

5. **Write the charter, show it and wait for a yes.** Use this frame, and keep what you show to what the user must decide on:

```
Status: draft
Goal: <what will exist, for whom, and what success looks like>
Learn from: <reference organisations, to be confirmed by research>
Way of thinking: <name, then the title of each principle> | none set: send me videos, links or names if you want one
Team: <role: mission, one line each>
Agents: <n> in the first round, about <n> in all
Rounds: up to 3, then I show you what is left and you choose. Say "until clean" and I go on without stopping
Will not do: <limits>
Assumed: <assumptions, and blanks only the user can fill>
Questions: <each with the answer you recommend>
The bar: <three to five checks you already know matter; research completes the list>
```

   Give both numbers of agents, without counting yourself. Almost every project needs a second round, which adds at least a new analyzer and a new enemy. Say that each agent uses the user's own usage allowance, and that even a small project can take hours. If the user sets a limit on agents or rounds, plan backwards from it: every round after the first needs two new judges. Name any inspiration you could not read, and anything you left out of one because it was illegal, unsafe or against a service's terms.

The user calling this skill and approving the roster is their request for these agents. You need no further permission to start the ones on it, but ask again before going well beyond it.

## 4. The six groups

Write each agent's brief from `references/briefs.md`. An agent knows nothing except its brief, so a thin brief gives thin work, and a way of thinking that is not in the brief does not exist for that agent. Run agents in parallel when neither needs the other's result, and run them one after another when they would touch the same files.

### Heads of project

You, always, because only you can talk to the user. You think, split up the work, coordinate and decide. For a crew or a studio, add one or two co-heads (for example a creative director and a technical director) who challenge the plan before work starts. In a squad nobody has that role, and your own decisions cause flaws like anyone's, so send the finished plan back to the researcher with the co-head's questions.

### Researchers

They come back with what the plan needs:

- **The bar**: how the reference organisations really do this, from sources they opened (talks, handbooks, published guidelines, postmortems), turned into 5 to 12 checks.
- **Facts**: audience, competitors, prior work, rules, technical limits.
- **Skills and tools**: which installed skills, connectors and tools fit, and which are missing.
- **Resources**: assets, data, licences, budget lines. Give a sourced price, or an estimate marked "to be confirmed by quote" with the message the user can send to get that quote.
- **Contractors**: where a human professional is needed (lawyer, translator, sound engineer, structural engineer), what to ask them, and what they usually charge.
- **Method**: the way of working that suits this project, and why.

For a squad, ask only for what this project needs, and drop budget and contractors when nothing is bought and nobody is hired.

Every claim has a source or is marked as a guess, including the numbers inside a check. If the findings show the roster is wrong, change it and tell the user in one line.

Then you write `team/plan.md`. Each task has an owner, the files it may change, what it needs first, and the checks it must pass. No two running tasks own the same file. Put the bar in the charter, with the two to four checks that make the way of thinking visible if there is one. Every check must be something a stranger could test: "a new player clears level 1 in under two minutes without reading any text", not "good onboarding". Agents cannot time a human or feel boredom, so give each check of that kind a form they can test (number of steps, what the first screen shows) and leave the human part to the user as a test to do by hand. Show the user the bar in a short message, since they have seen only its first lines, and go on unless it changes the goal, the size or the cost.

**When several makers build parts that must fit together,** write down first how the parts meet (names, formats, sizes, who calls whom), in a file they all use, and have the smallest complete piece working from start to end before anyone fills in the rest. Parts that were each "finished" alone are where the largest repairs come from.

**Prepare the means of testing before the making starts.** Analyzers and enemies must use the result for real, so make sure that agents can: a browser tool, a preview, a script that plays, reads or measures it. If it is missing, have it made first, in `team/tools/`, and name it in every brief. Keep it up to date when the result changes: a test user who does not know a new feature reports failures that are its own. Installing something needs the user's yes, so look first at what is already there.

### Executors

They work to the plan with every skill and tool that fits. When research found a missing skill, an executor writes one: a short playbook in `team/skills/<name>/SKILL.md`, tried on one small sample before anyone relies on it. They test their own work first, and they report what they did not finish.

### Analyzers

Independent. Give them the goal, the audience, the limits, the bar and the result. Do not give them the makers' reasoning or the way of thinking, or tell them what you hope they will find. They use the thing for real (run it, read it end to end, open it at the size people will see it), test every check in the bar, and report to you: what passes, what fails with proof, what could not be tested.

When the result is a plan for something that happens later (an event, a shoot, a launch), they walk it on paper: follow the schedule minute by minute as each person involved, recompute every sum, and play out a cancellation. CLEAN then describes the plan and not the event itself.

### Enemies

They want the project to fail. Give each a different angle from `references/briefs.md`: attacker, impatient user, rival, hostile critic, lawyer or regulator, bad luck. When the team has a way of thinking, one of them is also the blind follower; in a squad, the single enemy takes that angle on top of its main one. Each must show the failure, not just imagine it.

Enemies attack only this project's own material, on local or test copies. They never touch other people's systems, a live service, real accounts or real customer data, and they never destroy the original.

### Fixers

They repair the confirmed flaws, at the cause and not at the symptom, without breaking what works. Fixers are never the analyzers who will check the repair. They are usually someone new, but when the work is long to learn, its maker may do the repair: it is the check that must stay independent.

Prefer the repair that removes or simplifies something. One that adds a new behaviour is a new design, and it brings its own flaws: that is how a loop goes on for ever.

### Keeping the team running

- **An agent is cut off** (a usage limit, an error): look at what it left half done and test it, then resume the same agent if you can, or start it again from its brief. Save the work before every long stretch. Count nothing as examined until its report is in.
- **The user's allowance is tight:** run the judges on a cheaper model. If the user has a local or free model, give it small closed pieces that a test can check, and keep a record of what was used. Nothing private goes to an outside service without their yes.
- **Several agents test on one computer:** run at most two or three heavy tests at a time, or they slow each other down and report slowness that is not a flaw.
- **Leftovers:** each agent closes the programs it started and keeps its throwaway files in `team/tmp/`. Never close a program the team did not start; mention it to the user.

## 5. The loop

`scripts/flaws.py` is in this skill's folder. Run it with the project as the working directory. Only you write to the ledger; agents report to you. Run it with `--help` for the options. `fixed`, `check` and `accept` take several flaws at once.

```
python <skill>/scripts/flaws.py init
python <skill>/scripts/flaws.py add --title "..." --severity major --where "..." --evidence "..." --by enemy-1
python <skill>/scripts/flaws.py looked --role analyzer --by analyzer-1 --covered "..."
python <skill>/scripts/flaws.py fixed F-01 F-02 --by fixer-1 --note "..."
python <skill>/scripts/flaws.py round
python <skill>/scripts/flaws.py check F-01 --by analyzer-2 --result pass --note "..."
python <skill>/scripts/flaws.py gate
```

Before round 1, use the whole result yourself once, from start to end, as its user would. What you find there costs you minutes, and it would cost every judge the same time again.

Each round goes like this:

1. **Examine.** Judges examine a fixed copy that nobody changes until their reports are in. An analyzer and an enemy, both new to the work and never the same agent, examine it at the same time. In round 1 they go through everything. From round 2 on, the analyzer checks every repair (`check`), what is around it, and one complete normal use from start to end, while the enemy attacks what the fixes changed and what depends on it. Attacking the whole work afresh every time would turn up ever smaller things and never end. A flaw they meet elsewhere still counts. Record each finished examination with `looked`, saying what it covered.
2. **Confirm.** Reproduce each reported blocker and major yourself before you `add` it. For the others, exact steps and proof in the report are enough; write in the evidence which of the two it was. Merge duplicates and leave out what cannot be reproduced, with a line in the log. If a repair caused the flaw, say so with `--caused-by`. Reviewers asked for flaws will always find something, and chasing invented ones makes the work worse. To correct the ledger later, use `drop` or `severity` with a reason; the gate shows both.
3. **Gate.** Run `gate`. If it says CLEAN, deliver.
4. **Fix.** Otherwise fixers repair what is open. The steps that showed the flaw must fail on the old version and pass on the new one: a test that never failed proves nothing. Read each repair against the whole bar, not only against its own flaw, since it can break another check or a promise made to the user elsewhere. Mark each repair `fixed`, start the next `round`, and go back to 1. After round 3, ask the user before repairing anything more, unless they said "until clean".

**Severity.** Blocker: it does not work, or it harms someone. Major: it fails a check in the bar, or it stops people from reaching the goal although no check mentions it (then add the check). A failed check marked "way of thinking" is only minor, unless the user called it essential. Minor: a real flaw that people would notice in normal use. Polish: a matter of taste, a small refinement, or something nobody would notice without measuring it. Harm, wrong facts and legal problems are never polish. Polish never blocks the gate; fix it when it is cheap and list the rest.

When two reviewers disagree on a severity, apply these definitions, take the higher one if doubt remains, and log why. Do not change the definitions during a project.

**The work is done when `gate` says CLEAN**: an analyzer and an enemy both examined it in this round, and every flaw above polish is repaired and checked, dropped with a reason, or accepted by the user. A repair can only be checked in a later round, so work that changed is always examined again. Do not call the project finished before that, and do not lower a severity to get there.

**When it does not converge:**

- A repair fails its check twice: stop patching. The plan is wrong there, so rethink that part with the makers.
- New flaws keep coming from repairs: stop adding. Undo the repair or remove the feature, and see whether the flaw still matters.
- Three rounds without CLEAN, when the user did not say "until clean": stop there and repair nothing more, because a repair nobody checked would reach the user. What you hand over is then exactly what was examined. Show what is still open and let the user choose between accepting it as it is, one more round, and cutting scope, with your recommendation. When only small flaws are left, letting real people try it usually teaches more than another round. Only the user can accept a flaw (`accept`), and it stays in the final report.
- The user said "until clean": go on, with one line to them after each round (what is left, agents used so far). Stop and ask all the same if you reach a limit they set, or if two rounds in a row leave as many flaws as before.

If Python is missing, keep the ledger as a table in `team/flaws.md` and apply the same rules by hand.

## 6. Deliver

Check the result yourself against the charter. Put the full results in `team/report.md`: every check with pass, fail or not tested, and every flaw with what became of it. Then send the user a short message in plain words:

1. What was made, where it is and how to use it, and any blank only they can fill.
2. CLEAN or not, and what is still open, polish included. Name only the checks that failed, could not be tested or passed with a doubt.
3. The rounds in one line: flaws found, fixed, accepted, open.
4. What only a person can check, as a test of a few minutes, and what needs a professional.
5. The next step you recommend, if there is one.

"No flaw left" means that this team found no more. Say it that way, and not as a guarantee.

**When something changes afterwards** (a supplier says no, a tester writes back, the user has a new idea or sends another inspiration), do not start again. Update the charter or the plan, list what the change touches, have only those parts remade, then run one more round on them.

## What the team never does alone

Ask the user first, each time, before anyone spends money, contacts a person or a contractor, publishes or sends anything, creates an account, installs a third-party skill or package from an unknown source, or deletes something the team did not make.

The team learns from the reference organisations. It does not pretend to be them, claim a link with them, or copy their characters, brand or assets.

## Without subagents

On a surface with no agent tool, play the roles one after another, announcing each change of role. For analyzers and enemies, start again from the goal, the audience, the limits, the bar and the result only. Tell the user that these checks are less independent than with separate agents.
