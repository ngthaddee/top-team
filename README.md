# Top Team

A Claude skill that puts a full team of experts on your project, whatever the field: a game, an app, an event, a film, a campaign, a book, a study, a product.

It studies the project, asks you a few questions, proposes a team modelled on the best organisations in that field, and starts only when you say yes.

## The six groups

| Group | What they do |
|---|---|
| **Heads of project** | Think, plan, share out the work, decide |
| **Researchers** | Find the facts, the tools, the resources, the contractors, and how the best in the field really work |
| **Executors** | Make it, and write a new skill when one is missing |
| **Analyzers** | Check the result independently, without hearing the makers' excuses |
| **Enemies** | Try to break it: attacker, impatient user, rival, harsh critic, lawyer, bad luck |
| **Fixers** | Repair every confirmed flaw at its cause |

Then it goes back to the analyzers and the enemies, round after round, until no confirmed flaw is left open. After three rounds it stops and asks you: accept what is left, go on, or cut something. Say "until clean" at the start if you would rather it kept going.

## Give the team a way of thinking

Send videos, links, books, people, companies or a few words, and the team will think that way:

```
/top-team Build my portfolio site. Think like in these videos: <links>
/top-team Plan our open day, the way Disney runs its parks
/top-team Make a trailer for my podcast. Use "small team, big studio"
```

It reads your inspirations, keeps what they say about how to work (and not only how they look or what they promise), and turns it into 3 to 7 principles that you approve with the team. Makers follow them. Analyzers test that they show in the result, and one enemy looks for places where they were only claimed or followed blindly.

One is included: **small team, big studio**, for big-studio quality with no budget. To add your own, put a file in `skills/top-team/references/mindsets/` in the same format and list it at the end of `mindset.md`.

## What makes it different

- **Any field.** Rosters for 11 fields, and a method for building one for anything else.
- **A real quality bar.** "Like Nintendo" is turned into checks that a stranger could test, taken from how those organisations say they work.
- **A gate that cannot be talked round.** Flaws go into a ledger, and a small script says CLEAN or NOT CLEAN. A fixer cannot approve their own repair, and only you can accept a flaw. A flaw dropped or lowered in severity stays visible, with the reason.
- **It asks before it matters.** Spending, contacting people, publishing and installing from unknown sources always wait for you.

## Install

**Claude Code**, as a plugin:

```
/plugin marketplace add YOUR-USERNAME/top-team
/plugin install top-team@top-team
```

**Claude Code**, by hand: copy `skills/top-team` into `~/.claude/skills/`.

**Claude apps**: zip the `skills/top-team` folder and upload it where you manage your skills.

## Use

```
/top-team I want a small browser game for my kids
/top-team Prepare a charity concert for 300 people in 10 weeks
/top-team Here is my business plan. Find everything wrong with it and fix it
```

Installed as a plugin, the command is `/top-team:top-team`. To pick up a project later, call it again from the same folder: everything is kept in `team/`.

## Good to know

- **It cannot always read your inspirations.** Some pages need a sign-in, and it reads a video through its caption, subtitles and pictures. It tells you what it could not read.
- **It uses a lot of your allowance.** Every agent does its own work, and every round adds more. The charter tells you how many agents it plans before anything starts. In our trial, a small browser game for two children took 10 agents, three rounds and about five hours. They found 29 flaws and fixed 21; the last 8 were small and left for the user to decide.
- **"No flaw left" means that this team found no more.** It is not a guarantee.
- Law, health, structures, electricity and money still need a qualified professional. The team prepares that work and tells you who to ask.
- The ledger script needs Python 3.7 or later. Without it, the team keeps the ledger by hand.
- In apps without subagents, one Claude plays every role in turn, so the checks are less independent.
- The team learns from the organisations it names. This project has no link with any of them.

## Tests

```
python -m unittest discover tests
```

## Licence

MIT
