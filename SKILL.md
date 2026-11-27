---
name: retention-psychology
description: Audit a real app against six evidence-checked retention laws (triggers, ease of the core action, defaults, variable rewards, stopping cues, stored value), then recommend ethical, measurable changes tied to the app's own code and values. Use whenever the user asks why users don't come back, how to raise D1/D7/D30 retention, make an app habit-forming or "addictive", improve notifications, streaks, onboarding, rewards, empty states or the home screen's core action, or mentions Hooked, Fogg, Duolingo/TikTok-style engagement, even if they never say "retention".
---

# Retention psychology: analyse the app first, then apply the laws

The six laws come from a popular app-design video (summary: `references/source-video.md`). Each one has a research file that checks the video's claims against the science and adds guardrails. Trust the research files over the video where they disagree.

| # | Law | Core question | Reference |
|---|-----|---------------|-----------|
| 1 | The Itch | Which feeling makes someone open this app, and do our triggers speak to it at the right moment? | `references/01-itch-triggers.md` |
| 2 | The Lazy Thumb | How many steps does the core action take, and can a thumb reach it? | `references/02-lazy-thumb-ability.md` |
| 3 | The Paved Path | Is the core action the first thing seen, and does every decision have a good default? | `references/03-paved-path-defaults.md` |
| 4 | The Slot Machine | What is the real reward, and has it become predictable? | `references/04-slot-machine-variable-rewards.md` |
| 5 | The Bottomless Pit | Where does the app leave people at a dead end? | `references/05-bottomless-pit-stopping-cues.md` |
| 6 | The Piggy Bank | If someone uninstalls today, what do they lose? | `references/06-piggy-bank-stored-value.md` |
| G | Guardrails | Is this lever honest, legal, and allowed by the stores and the app's own values? | `references/07-guardrails-ethics-law-stores.md` |
| M | Measurement | What do we log, and how do we test the change? | `references/08-measure-habit-retention.md` |

Each reference file has the same sections: the video's claims checked, the science (with effect sizes and replication status), how to find the law in an app (UI and per-stack code signals), a 0-3 scoring rubric, design moves ranked by evidence, guardrails, measurement, and sources. Read only the files the task needs; a full audit needs all eight.

## Calibrate before you cite

The research found the video's direction mostly right and several of its numbers wrong. Use the corrected versions, and say so when the user quotes the video:

- **Organ donation defaults**: "effective consent" was 4-27.5% in opt-in countries against 86-99.98% in opt-out ones, and those are registrations; actual donations differ far less. Defaults average d = 0.68 across 58 datasets with very high heterogeneity, so they are strong but not guaranteed.
- **Choice overload** averages close to zero across studies; it appears only with hard choices and unclear preferences. Cut choices to clear the path to the core action, and don't promise big lifts from cutting choices alone.
- **Habits take time**: Lally et al. found about 66 days on average (range 18-254). Nothing in this skill makes a habit in a week.
- **Notification gains are small**: Duolingo's KDD 2020 bandit moved DAU about 0.5%. Timing and relevance help; volume costs opt-outs.
- **Solid company data points**: Duolingo counting a streak after one lesson (+3.3% D14 retention), TikTok's internal "habit moment" at 260 videos (Kentucky complaint, 2024). Treat company-reported numbers as moderate evidence from one product.
- **Wrong or weak**: Raskin's figure is 200,000 lifetimes a day, an unpublished estimate; Wansink's bottomless soup bowl replicated at about half the original effect, from an author with many retractions; "we miss you" underperforming has no public controlled test.

When evidence strength matters, label it: **strong** (meta-analysis or replicated experiments), **moderate** (single good experiment or a company A/B test with numbers), **weak** (anecdote, practitioner opinion), **contested** (failed replications or conflicting meta-analyses).

## Step 1: Analyse the app (always first)

Recommendations that ignore what the app is and what it already does are generic, and generic advice is the failure this skill exists to prevent.

1. **Map the code.** Run `python scripts/scan_app.py <repo_root> --out <scratch>/retention-map.md` (standard library only; about a minute on a 2,000-file repo). It lists product docs, screens, and per-law leads (notification code, empty states, rewards, defaults, stored data, analytics, opt-outs) plus user-facing copy from the base locale. Hits are leads to read, never findings.
2. **Read the product's own rules.** README, CLAUDE.md / AGENTS.md, any constitution, principles, specs, notification and onboarding docs the map lists. Note the red lines (quiet hours, opt-in only, no guilt copy, audience age). The app's own values outrank any lever here.
3. **Write the app profile** (keep it short, cite files):
   - Who uses it and the internal trigger: the feeling or moment that should make them open it.
   - The core action, step by step from launch, with the step count.
   - What opens on launch, and what happens after the core action is done.
   - Current triggers: every notification, badge, widget, email, with copy, timing and opt-in path.
   - Current rewards and how predictable they are.
   - Stored value: what accumulates and what would be lost on uninstall.
   - What is measured today (analytics events, experiments, flags).
4. **Look at the running product when you can** (web build, simulator, device). Count taps for real; code alone misreads flows.

## Step 2: Score each law

For each law, read its reference file, then score 0-3 with that file's rubric. Every score needs evidence: `file:line`, a screen, or a copy string. Unknown is a valid score; say what would settle it.

## Step 3: Filter through the guardrails

Read `references/07-guardrails-ethics-law-stores.md` before recommending anything; its **Decision checklist** and **Red lines: never recommend** list sit at the end of its Guardrails section. The core test: recommend a lever only if a user who understood it would choose it, could stop it as easily as start it, and the law, the stores and the app's own values allow it. Drop or reshape any move that fails that test or crosses a red line there or in the app's own docs. If the user asks for something on the red-line list, say plainly why it's out and offer the closest honest alternative. Typical reshaping: "remove stopping cues" becomes "no dead ends, with a clear and respected finish"; "track everything" becomes "log the few events that answer a question, with consent"; "make rewards random" becomes "vary delight inside a reliable core", never paid randomness.

## Step 4: Recommend

Write the report to `docs/retention-audit-YYYY-MM-DD.md` in the user's repo unless they name another place. Do not change app code unless the user asks; when they do, implement the top items one at a time and verify each in the running app.

Report structure:

```markdown
# Retention audit: <app> (<date>)
## App profile            (from Step 1, with file references)
## Scorecard              (law | score 0-3 | evidence | biggest gap)
## Top recommendations    (ranked by impact x confidence / effort)
   For each: law, the change (files, screens, draft copy), why it should work
   (science + evidence strength: strong / moderate / weak / contested),
   guardrail check, metric + experiment.
## Do not do              (levers rejected and why)
## Instrumentation gaps   (events to add, from the measurement file)
```

State evidence strength honestly. Company anecdotes (a single A/B number from a blog) are weak evidence; meta-analyses are strong; findings with failed replications are contested.
