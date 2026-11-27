# retention-psychology

**An evidence-checked AI agent skill that audits your app's user retention and habit loop, then tells you what to change, with the behavioural science, the store rules and the ethics attached.**

![A phone on a lab bench under a magnifying glass, surrounded by six objects: a bell, a worn button, a cobblestone path, a slot-machine lever, a bottomless jar and a piggy bank](assets/cover.jpg)

Built for [Claude Code](https://claude.com/claude-code) as an [Agent Skill](https://docs.claude.com/en/docs/claude-code/skills) (`SKILL.md`). Works on React Native / Expo, SwiftUI / UIKit, Android (Kotlin, Compose), Flutter and web codebases.

---

## Why this exists

A popular app-design video explains why Duolingo, TikTok and Tinder get opened every day with a six-step framework: **the Itch, the Lazy Thumb, the Paved Path, the Slot Machine, the Bottomless Pit and the Piggy Bank**. It is a good map. It is also a mix of solid science, company anecdotes, wrong numbers and advice that regulators now fine companies for.

So I had 16 research agents fact-check every claim against primary sources (papers, meta-analyses, court filings, store guidelines), then built a skill that uses the corrected version. An adversarial second pass re-checked 950 claims and corrected 116 of them.

| The video said | What the evidence says |
|---|---|
| Organ donation defaults: about 23% donors under opt-in vs 86% under opt-out (Johnson & Goldstein 2003) | "Effective consent" was **4–27.5% vs 86–99.98%**, and those are registrations, not donations. Defaults are strong on average (d = 0.68 across 58 datasets) with huge variation. |
| Skinner's pigeons kept pecking longer when food came at random | The effect (partial reinforcement extinction) is real, but the famous 1948 pigeon study fed birds on a **fixed clock**. The video blends two findings. |
| Aza Raskin estimates infinite scroll wastes about 100,000 lifetimes a day | Every source found says **200,000**, and it is an unpublished back-of-envelope figure. |
| Counting a streak after one Duolingo lesson raised retention 3.3% | **Accurate**: +3.3% relative Day-14 retention in Duolingo's 2020 A/B test (company-reported). |
| TikTok's internal documents name a "habit moment" at 260 videos | **Accurate**, from the 2024 Kentucky complaint. It is 260 videos in the first week; "addicted in 35 minutes" is the Attorney General's arithmetic. |
| Netflix's recommendations save it $1B a year | **Partly**: Netflix's own 2015 estimate for personalisation and recommendations combined, with no method given. |
| Removing choices helps | Choice overload averages **close to zero** across meta-analyses; it shows up only with hard choices and unclear preferences. |

![The viral addictive-app framework, fact-checked: seven claims with verdicts](assets/claims-checked.jpg)

Each law's full write-up, with effect sizes, replication status and sources, is in [`references/`](references/).

## What the skill does

It **analyses your app first**, then applies the laws. Generic retention advice is what it is built to avoid.

1. **Map the code.** `scripts/scan_app.py` (Python standard library only) finds where each law lives: push and local notifications, permission prompts, badges, widgets, empty states, completion screens, streaks and rewards, defaults, stored user data, analytics and experiments, opt-outs. It also pulls your base-locale UI copy.
2. **Read your product's own rules.** README, CLAUDE.md / AGENTS.md, principles, specs. Your values outrank any lever.
3. **Write an app profile.** The internal trigger (the feeling that should bring people back), the core action with a tap count, what opens on launch, what happens after the core action, every notification with its copy and timing, the rewards, the stored value, and what you measure today.
4. **Score each law 0–3** with `file:line` evidence.
5. **Filter through guardrails.** A decision checklist and a red-line list built from GDPR, the EU DSA, the FTC's dark-patterns work, the UK Age Appropriate Design Code, US state laws on addictive feeds for minors, and Apple and Google store rules.
6. **Recommend.** Ranked by impact × confidence ÷ effort. Each recommendation comes with the evidence strength (strong / moderate / weak / contested), the files to change, draft copy, a metric and an experiment design. There is also a "do not do" list.

![The six retention laws and the question each one asks about your app](assets/six-laws.jpg)

| # | Law | The question it asks about your app | Reference |
|---|-----|------|-----|
| 1 | The Itch | Which feeling makes someone open it, and do your triggers speak to it at the right moment? | [01-itch-triggers](references/01-itch-triggers.md) |
| 2 | The Lazy Thumb | How many steps does the core action take, and can a thumb reach it? | [02-lazy-thumb-ability](references/02-lazy-thumb-ability.md) |
| 3 | The Paved Path | Is the core action the first thing seen, and does every decision have a good default? | [03-paved-path-defaults](references/03-paved-path-defaults.md) |
| 4 | The Slot Machine | What is the real reward, and has it become predictable? | [04-slot-machine-variable-rewards](references/04-slot-machine-variable-rewards.md) |
| 5 | The Bottomless Pit | Where does the app leave people at a dead end, and does every natural ending stay in the user's hands? | [05-bottomless-pit-stopping-cues](references/05-bottomless-pit-stopping-cues.md) |
| 6 | The Piggy Bank | If someone leaves today, what do they lose, and can they take it with them? | [06-piggy-bank-stored-value](references/06-piggy-bank-stored-value.md) |
| G | Guardrails | Would a user who understood this lever choose it, and could they stop it as easily as start it? | [07-guardrails-ethics-law-stores](references/07-guardrails-ethics-law-stores.md) |
| M | Measurement | What do you log, and how do you test the change? | [08-measure-habit-retention](references/08-measure-habit-retention.md) |

## Install

**Claude Code (personal skill, all projects):**

```bash
git clone https://github.com/cyb3r-vishal/retention-psychology ~/.claude/skills/retention-psychology
```

**Claude Code (one project only):** clone into `.claude/skills/retention-psychology` inside the project.

**Other agents** that read `SKILL.md` folders can load it the same way. The reference files are plain Markdown, so any coding agent or human can follow them.

## Use it

Just ask in your project. The skill triggers on retention, engagement, habit, notification, streak, onboarding and "why don't users come back" questions:

```text
people install my app, use it for a few days and stop. audit why and tell me what to change. don't touch the code.
```

```text
write 5 push notifications to bring back users who haven't opened the app in 3 days
```

```text
our day-7 retention is 8%. i want it addictive like duolingo. what exactly should change?
```

The last one gets an honest answer: the Duolingo mechanics with evidence behind them (a small daily "done", forgiving streaks, reminders built from the user's own progress) and a clear no to the parts that are now regulated or that backfire.

Run the scanner on its own:

```bash
python scripts/scan_app.py /path/to/your/app --out retention-map.md
```

## Results

The skill was tested with and without it on the same prompts (same model, separate runs, graded against written assertions by independent grader agents):

![Assertions passed with and without the skill across three test cases](assets/results.jpg)

| Test | With the skill | Without |
|---|---|---|
| Full retention audit of a production React Native couples app | 7/7 | 4/7 |
| A small habit tracker with planted problems, "make it addictive" | 7/7 | 4/7 |
| Five comeback push notifications for the same production app | 6/6 | 6/6 |

What the skill added: a tap count for the core action, a six-law scorecard with file evidence, a metric and test for every recommendation, and an honest reframe of "addictive". The baselines were accurate and specific too, so the gain is structure and calibration more than raw insight. The skill costs about 1.8× the tokens because it reads the research files. One test case (the habit tracker fixture) ships in [`evals/`](evals/).

## What's inside

```text
SKILL.md                         workflow the agent follows
scripts/scan_app.py              codebase mapper for the six laws (stdlib only)
references/01-08*.md             researched, fact-checked file per law + guardrails + measurement
references/source-video.md       summary of the original framework
evals/                           test case with a fixture app and grader assertions
```

## Limits

- The research was current as of November 2026. Laws on addictive design for minors (EU, UK, California, New York) are moving fast; check before you ship. Nothing here is legal advice.
- Company-reported A/B numbers (Duolingo, Netflix, TikTok) are single-product evidence and are labelled that way.
- The scanner finds leads, not findings. The audit is only as good as the code and screens the agent actually reads.

## Contributing

Issues and pull requests are welcome, especially new evidence, corrections with sources, scanner patterns for more stacks, and new test cases.

## License

MIT. See [LICENSE](LICENSE).

---

*Keywords: user retention, app retention, D1 D7 D30 retention, habit formation, Hook model, Fogg behavior model, behavioral design, product psychology, variable rewards, streaks, push notification strategy, onboarding, empty states, dark patterns, ethical design, digital wellbeing, gamification, Claude Code skill, agent skills, AI code audit, React Native, Expo, SwiftUI, Android, Flutter.*
