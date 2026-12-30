# Top Team

A Claude skill, packaged as a Claude Code plugin. It puts a team of agents on any project: heads, researchers, executors, analyzers, enemies and fixers, looping until no confirmed flaw is open. There is no app to build. The product is text that Claude follows, plus one small Python script.

## Where things are

| Path | What it is |
|---|---|
| `skills/top-team/SKILL.md` | The skill itself. Everything starts here |
| `skills/top-team/references/briefs.md` | The brief for each group of agents |
| `skills/top-team/references/fields.md` | Rosters by field, read one section at a time |
| `skills/top-team/references/mindset.md` | How to turn inspirations into principles |
| `skills/top-team/references/mindsets/` | Ready-made ways of thinking, listed at the end of `mindset.md` |
| `skills/top-team/scripts/flaws.py` | The flaw ledger and its gate |
| `.claude-plugin/` | Plugin and marketplace manifests |
| `tests/` | Tests for the files and for the ledger |

Only `skills/top-team/` is the skill. Whoever installs it by hand copies that folder alone, so nothing in it may depend on a file outside it.

## Check a change

```
python -m unittest discover tests
claude plugin validate .
```

Run both before every commit. The validator gives two warnings that are known and do no harm: there is no icon, and this file is not part of the installed plugin (it is for whoever works on the repository). The tests do not read the prose: after changing what the skill tells Claude to do, try it on a small real project too.

## Rules to keep

These are the reason the skill works. Do not weaken one to make a text shorter or a run faster.

- Whoever made or fixed something never judges it. Analyzers and enemies start fresh, without the makers' reasoning.
- `flaws.py` decides whether the work is done, and only the user can accept a flaw. In the script, change a rule together with its test.
- The team asks the user before it spends money, contacts anyone, publishes, creates an account, installs from an unknown source or deletes what it did not make.
- After three rounds it stops and asks, unless the user said "until clean".

## Writing

- Plain, short sentences that a person who does not program can follow. Give the reason for a rule.
- Keep `SKILL.md` under 500 lines. Details belong in `references/`, with a line in `SKILL.md` saying when to read them.
- In the header of `SKILL.md`, `description` is one line of at most 1024 characters, without a colon followed by a space.
- `flaws.py` uses the standard library only, runs on Python 3.7 and must still read ledgers made by older versions.
- A new way of thinking has 3 to 7 principles, each with `From:`, `We do:`, `We don't:` and `Visible when:`. Copy the shape of the existing one and list it in `mindset.md`.
- When the behaviour changes, change `README.md` as well, and raise `version` in `.claude-plugin/plugin.json`.

## This repository is public

No names of clients, private projects, email addresses, local paths or keys, in files or in commit messages. Name reference organisations only to learn from them, never as partners.
