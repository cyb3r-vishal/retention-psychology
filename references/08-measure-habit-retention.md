# 8. Measuring habit and retention — Define retention on the core action, read it by cohort, and prove every lever with a randomized test and a long holdout

Scope: cross-cutting. This file tells the auditor what to instrument, how to read retention, and how to test any change made under laws 1-6. Citation keys in square brackets point to the numbered list under Sources. "Search-level" means the figure came from a search result or secondary summary and the primary text was not opened in this research. Identifiers marked * were confirmed in the cited docs; the rest are common names not verified here.

## The video's claims, checked

| Claim | Verdict | What the evidence says |
|---|---|---|
| These six levers are why Duolingo, TikTok and Tinder get opened every day. | Unverifiable | No public experiment isolates the share of any company's retention that these levers cause. Only randomized experiments attribute cause; observed correlations can point either way [22]. Duolingo's former growth lead calls the streak-retention link "correlation and selection bias" and credits many tested changes [17]. |
| Counting the streak after one lesson instead of the full daily goal raised Duolingo retention 3.3%. | Accurate | A/B test, relative lifts: Day-14 retention +3.3%, daily active learners +1%, daily learners on a streak +10.5% (+19% for new learners); fewer learners reached their daily goal [43]. One metric at one horizon; no confidence intervals published. |
| Cal AI's 15 million downloads in two years show the power of ease. | Partly accurate | The download count is company-reported (see file 02) [44]. Downloads measure acquisition, not retention: the median product in Amplitude's data keeps 1.95% of new users on day 7 [4], and app-wide D30 averages of roughly 2-8% are typical [9][11][12]. |
| TikTok's internal documents name a "habit moment" after 260 videos. | Accurate | The Kentucky complaint reproduces a TikTok funnel in which the habit moment is "260 videos or more during the first week" (¶220; see file 04) [45]. It is an activation-style threshold, a correlate of later retention, not a measured habit. |
| Netflix's recommendations save it about $1B a year. | Partly accurate | A 2015 company estimate that "the combined effect of personalization and recommendations" saves "more than $1B per year" through lower churn, with no published method (see file 06) [46]. Useful as an example of pricing retention, not as a benchmark. |
| A meditation app forgotten by day three failed to attach to the user's stress. | Partly accurate | Early loss is the norm: most churn happens early [3]; Amplitude's median product falls from 4.33% on day 1 to 1.29% on day 14 [4]; OneSignal's health and fitness apps average 28% on D1 and 8.48% on D30 [9]. A day-3 drop does not show why people left. |
| Implied: these levers turn an app into a daily habit quickly. | Wrong | Habit formation took a median of 66 days (range 18 to a predicted 254) in Lally et al. [1][48]; a 2024 review found medians of 59-66 days, means of 106-154 days and individual times of 4-335 days [2]. D7 or D30 retention cannot show that a habit has formed. |
| Often attached to this framework: Facebook found users who reached 7 friends in 10 days stayed. | Partly accurate | Repeated by Sequoia's data science team [3] and attributed to a 2013 talk by Chamath Palihapitiya [21], which I did not view. A profile of Meta's Naomi Gleit says she "had to double-check" whether it was 7 friends in 10 days or 10 in 14 [20]. No data was published. Andrew Chen, who popularised the method, says to confirm such a metric with A/B tests [19]. |

## The science

**Mechanism.** Retention is a survival measure: the share of a cohort (users who started in the same period) who perform a defined return event at a later time [3]. Habit is a different thing: an automatic, context-cued response built by repetition, which research measures with self-reported automaticity ("I do it automatically", "I do it without thinking") [1]. An app cannot see automaticity, so it has to use proxies: regular use at the product's natural frequency, the share of sessions that start without a prompt, and use that continues when prompts stop. Retention also moves with who was acquired, when, and how often they were prompted, so only a randomized experiment can attribute a retention change to a design change; activation thresholds and other correlations only generate hypotheses [19][22]. Short tests mislead both ways: novelty inflates early effects, and user learning can grow or reverse them over months [23][24][26][27].

**Key studies and data**

*Habit formation time*
- **Lally, van Jaarsveld, Potts & Wardle (2010).** 96 volunteers recruited (82 completed) repeated one self-chosen eating, drinking or exercise behaviour daily for 84 days and rated its automaticity online each day. Median time to reach 95% of the modelled automaticity plateau: 66 days, range 18 to a predicted 254 days (extrapolated for people still rising at day 84). The median comes from the 39 of 82 participants whose curves fit the model well; press summaries call it an "average" [1][48]. About half had not reached a habit-level score by day 84. One missed day had little effect, but many missed repetitions lowered the plateau. Exercise took about 1.5 times as long as eating or drinking (median 91 vs 59-65 days), a subgroup difference reported as not statistically significant [1][48]. Limits: one sample, self-report only, under half the sample in the headline figure. Figures from the BPS Research Digest and a secondary analysis [48]; the paper itself returned 403.
- **Singh, Murphy, Maher & Smith (2024),** systematic review and meta-analysis, 20 studies, 2,601 participants. Four studies reported formation times: medians 59-66 days, means 106-154 days, individual range 4-335 days. Habit scores rose from pre- to post-intervention, SMD 0.69 (95% CI 0.49-0.88). 11 studies had high risk of bias. Frequency, timing (morning practice), enjoyment, planning and self-chosen habits were linked to stronger habits [2]. Abstract-level; the full text returned a browser check.

*Retention curves and cohorts*
- **Sequoia data science guide** [3]: the curve plots the share of a cohort still returning. A curve that flattens means some users keep coming back, and a higher plateau means a healthier product; a curve that keeps falling toward zero suggests no product-market fit; a "smiling" curve rises as lapsed users return. In a cohort triangle, horizontal patterns point to cohort causes (an acquisition campaign), diagonal patterns to calendar events (an outage), vertical patterns to renewals. Split long-term retention into a chain (D1/D0, D7/D1, ...) to see where users are lost. Measure at the product's natural frequency (daily for social and games, quarterly for travel). The event should be meaningful: a completed ride, a message written or read. Examples: casual puzzle games about 7-10% D30, well-known strategy games above 30%; Poncho cut sign-up questions and raised D7 from 60% to 80%.
- **Amplitude** [6]: use a meaningful return event ("completed a task", not "opened the app"), keep definitions identical across cohorts, and match the interval to natural frequency.
- **Definitions differ by tool.** Mixpanel's "On" mode counts users who return on that exact day; its default "On or After" (unbounded) mode counts anyone who returns then or later, so it always reads higher. Under rolling intervals, "Day 1" means 24-48 hours after the user's first event [7]. Never compare numbers computed with different modes.

*Benchmarks (use as context only; definitions and samples differ)*

| Source | Data | Population and definition | D1 | D7 | D30 or longer |
|---|---|---|---|---|---|
| Amplitude benchmarks [4] | 2026 edition; period not stated | 2,500+ companies; % of new users returning on that day | P50 4.33%, P75 11.09%, P90 20.79% | P50 1.95%, P75 5.59%, P90 12.38% | Month 1: P50 5.57%, P90 25.08%; Month 3: P50 3.11%, P90 17.58% |
| Amplitude 2025 report [5] | 2025 | 2,600+ companies | | 7% on day 7 = top quartile | 69% of top day-7 products were also top at three months |
| OneSignal [9] | Published Sep 2024 | Apps using OneSignal, 12 categories | Avg 28.29% (Lifestyle 25%, Productivity 32.86%) | Avg 17.86% | Avg 7.88% (Lifestyle 5.94%, Games 7.67%, Education 8.02%, Health & Fitness 8.48%, Productivity 9.63%) |
| Adjust gaming report [10] | 2025 vs 2024 | Gaming apps, global | 27%, stable; family games 18% to 23% | | |
| Adjust blog [11] | Year not confirmed; search-level | All apps | ~26% (iOS 27%, Android 24%) | ~13% | ~7% (iOS 8%, Android 6%) |
| AppsFlyer [12] | Q3 2024; search-level | Per-app average | Fell 4% YoY | | iOS 3.7%, Android 2.1% |
| Sensor Tower via GameDev Reports [13] | Dec 2025 | Top 25 casual games | | 14.9% (Dec 2025 snapshot; multi-year trend not in the summary) | Top 25 midcore games keep 4-5% over a year, and falling |
| a16z, Bryan Kim [14] | Mar 2023 | "Good / great" for seed-stage consumer social apps (a16z private benchmarks of hundreds of early-stage apps) | 60% / 70% | 40% / 50% | 25% / 30%; DAU/MAU 40% / 50%+ |
| Rachitsky & Winters [16] | Jun 2020 | Expert opinion; user retention at 6 months | | | Consumer social ~25% / ~45%; transactional ~30% / ~50%; consumer SaaS ~40% / ~70% |

The medians differ by an order of magnitude because the populations differ: Amplitude counts every first visit (web included), OneSignal covers apps that installed a push SDK, a16z describes targets for promising early-stage social apps. Mixpanel's 2026 report (3.7T events, 12K+ companies) gives DAU/MAU stickiness from the high teens up to 88% (APAC entertainment) by industry and region and a 1.7% one-week retention for North American iGaming, but neither page says how the ratios or one-week retention are computed [8]. The best benchmark is the app's own earlier cohorts.

*Activation ("aha") metrics*
- **Method.** Andrew Chen's recipe: define a success metric (for example active days in the last 28), pull a recent signup cohort with candidate inputs (friends, content created), look for correlations, run a regression if needed, then raise the input for a random subset and check that success follows [19].
- **The trap.** Office 365 users who see error messages and crashes churn less; heavy users simply see more errors. The correlation says nothing about whether to show more errors [22]. Activation thresholds share this problem: users who reach 7 friends or 260 videos may differ from those who do not before the app does anything.

*Stickiness*
- DAU/MAU averages away the distribution. The Power User Curve (L30 or L7: a histogram of users by days active in the month or week) shows it; a "smile" with a bump at 25-30 days means a daily-use core. a16z wrote in 2018 that Facebook's curve leans right, "with 60%+ of its MAUs coming back daily" (no date or source given for the figure) [15]. a16z's social targets are DAU/MAU 40% good, 50%+ great, and L5+ (active 5-7 days a week) 40% / 50%+ [14]. Sequoia notes DAU/MAU correlates with retention and an engagement decline is an early warning [3]. Daily stickiness is the wrong target for products with weekly or monthly natural use [3].

*Duolingo's growth model*
- Every user sits in one state each day: new; current (active today and at least once in the prior 6 days); reactivated (back after 7-29 days); resurrected (back after 30+ days); at-risk WAU; at-risk MAU; dormant. Each state has a daily transition rate: CURR (current-user retention rate), NURR, RURR, SURR [17][18]. Duolingo's blog calls these "transition probabilities" monitored as retention rates (CURR: the daily rate at which current users stay current; the blog gives no formula) and says current users are about 90% of DAU [18].
- Sensitivity test: moving each rate 2% per quarter for three years, CURR had 5 times the DAU impact of the next-best rate [17]. Reported results: DAU up 4.5x over four years, CURR up 21%, daily churn of the best users down over 40%, leaderboards +17% learning time with highly engaged learners tripling [17]. Company-reported, no confidence intervals. Duolingo's own caveats: averages hide segments, the model encodes the team's assumptions, and moving CURR had to be validated with A/B tests [18]. Mazal also reports that aggressive notification testing leaves opted-out users "opted out forever", so the team's rule was "protect the channel": no increase in notification quantity without strong justification and CEO approval [17].

*Experimentation*
- **Kohavi, Tang & Xu (2020).** The Overall Evaluation Criterion (OEC) must be measurable within the test yet believed to drive long-term goals; active days per user is an example. Bing's ad-headline change raised revenue 12% (over $100M a year in the US alone) "without significantly hurting key user-experience metrics", and was replicated multiple times. Experiments need thousands of users [22].
- **Dmitriev, Gupta, Kim & Vaz (2017, Microsoft).** Guardrail metrics are ones a change should not significantly harm even if they are not its goal. A sample ratio mismatch (unexpected split of users between arms) usually invalidates a result. Novelty example: a coach mark raised top-site clicks 2.07%, but the effect existed only on the visit the coach mark was shown. Power example: a +0.5% page-view change was not significant because only a 7.8% change was detectable at 80% power. They recommend 80% power for success and guardrail metrics, segmenting effects by day or visit, and correcting for multiple segments [23].
- **Sadeghi et al. (2021, Microsoft):** a difference-in-differences estimator of user learning (novelty and primacy) applied across many experiments [24]. **Fabijan et al. (2019):** sample ratio mismatch taxonomy from four companies and 25+ products [25]. Microsoft's experimentation team, citing this paper, reports that about 6% of its A/B tests have an SRM [25].
- **Long-term effects.** Google ran treatments for about three months with post-period and cookie-cookie-day designs; users' response to ads followed the average quality of ads seen, and Google cut mobile ad load by about 50% over two years with positive user and business impact [26]. Facebook sent fewer, more relevant notifications to a holdout for about a year: visits first fell, then recovered and exceeded control (effect size not published; read via a repost) [27]. LinkedIn randomly dropped about half of generated emails for a week: page views fell 2.6%, and the send-all group had 45% more unsubscribes and spam reports [28]. In LinkedIn's notification system, a policy that sent 7.72% more notifications lost 0.69% WAU and 7.79% CTR, while one that sent 1.73% fewer gained 0.24% sessions and 0.18% WAU; the authors run guardrails on volume or disables and warn that greedy optimisation of immediate engagement harms long-term engagement [30]. Earlier work (abstract-level): LinkedIn balanced engagement against send volume with constrained optimisation [29] and modelled how notifications move users between states, used to optimise delivery time [31]; Pinterest set per-user volume to optimise long-term engagement and reported lower volume with higher CTR and site engagement [32]. Duolingo keeps 5% of notification sends on random templates as an ongoing holdout; five months after launch the bandit beat it by 2.5% on its reward [47].

**Boundary conditions**
- Benchmarks are not comparable across vendors (see table); compare against your own past cohorts and the same definition.
- Prompted retention is not habit. Notification opens lift D-N retention while the Lally data suggest habit needs months of repetition [1]; check whether use survives a notification holdout [27].
- Cohort mix: a paid campaign or a store feature changes who is in a cohort, so a curve can move with no product change [3].
- Calendar effects (holidays, outages) hit all cohorts on the same dates [3]; randomized arms cancel them, before/after comparisons do not.
- Small apps cannot detect small lifts. Retention effects from single changes are often about 0.2-3.3% relative [30][43][47]; with a few thousand users only large effects are detectable [22][23].
- Novelty fades and primacy grows [23][24]; fresh notification copy decays (Duolingo chose a 15-day half-life for its repeat-template penalty, guided by earlier A/B tests) [47].
- Network products violate "users in treatment do not affect control" [22]; test at cluster level or accept bias.
- Optimising attention can hurt the user's task: Microsoft warns that novelty-driven features can capture attention while "distracting the users from the actual task" [23].

## Finding it in an app (audit)

**What to look at in the running product and its data**
- The analytics dashboard: is there a retention chart on the core action (not app open), split by signup cohort, in "on day N" mode? Is there a cohort triangle?
- The tracking plan: a list of events with owners, properties and the metric each feeds. Missing plan = events nobody reads.
- Experiment tooling: feature flags with random assignment, a results view, and any long-lived holdout.
- Server-side notification logs: sends, opens, and per-user volume caps.
- Consent: the first-run flow, the privacy policy, the App Store privacy label, the Play Data safety form, and whether analytics starts before consent.
- Guardrail sources: store ratings and reviews, support tickets, refund requests, notification disable rates.

**What to search for in code**
- React Native / Expo: `@react-native-firebase/analytics` with `logEvent`*, `logScreenView`* (logs `screen_view`*), `setUserId`*, `setUserProperty`*, `setAnalyticsCollectionEnabled`*, `setConsent`*, `resetAnalyticsData`*; `firebase.json` key `analytics_auto_collection_enabled`*; Podfile `$RNFirebaseAnalyticsWithoutAdIdSupport`* [42]. Also `posthog-react-native`, `@amplitude/analytics-react-native`, `mixpanel-react-native`, `@segment/analytics-react-native`, `expo-tracking-transparency` / `requestTrackingPermissionsAsync`, `Notifications.getPermissionsAsync`; flags: `@react-native-firebase/remote-config`, `fetchAndActivate`, `statsig`, `@growthbook/growthbook-react`, `useFeatureFlag`, `getFeatureFlag`.
- SwiftUI / UIKit: `Analytics.logEvent`, `Analytics.setAnalyticsCollectionEnabled`*, Info.plist keys `FIREBASE_ANALYTICS_COLLECTION_ENABLED`*, `FIREBASE_ANALYTICS_COLLECTION_DEACTIVATED`*, `GOOGLE_ANALYTICS_IDFV_COLLECTION_ENABLED`*, `GOOGLE_ANALYTICS_DEFAULT_ALLOW_AD_PERSONALIZATION_SIGNALS`*, SPM product `FirebaseAnalyticsCore`* (no IDFA) [41]; `ATTrackingManager.requestTrackingAuthorization`, `ASIdentifierManager`, `PrivacyInfo.xcprivacy` with `NSPrivacyTracking` and `NSPrivacyCollectedDataTypes`, `TelemetryDeck`, `Mixpanel.mainInstance().track`, `UNUserNotificationCenter` `getNotificationSettings`.
- Android (Kotlin, Compose): `FirebaseAnalytics.getInstance`, `logEvent`, `setAnalyticsCollectionEnabled`, `setConsent`, manifest meta-data `firebase_analytics_collection_enabled` and `google_analytics_adid_collection_enabled`, permission `com.google.android.gms.permission.AD_ID`, `NotificationManagerCompat.areNotificationsEnabled()`, `FirebaseRemoteConfig`.
- Flutter: `firebase_analytics` (`FirebaseAnalytics.instance.logEvent`, `setAnalyticsCollectionEnabled`), `posthog_flutter`, `mixpanel_flutter`, `amplitude_flutter`, `app_tracking_transparency`, `firebase_remote_config`, `firebase_messaging` `getNotificationSettings`.
- Web: `gtag('event'`, `gtag('consent', 'default'`, `analytics_storage`, `posthog.capture`, `posthog.opt_out_capturing`, `mixpanel.track`, `amplitude.track`, `analytics.track(` (Segment), `plausible(`, `navigator.sendBeacon`, `Notification.permission`, consent-banner code (`CookieConsent`, `OneTrust`).
- Data layer: BigQuery Firebase export tables `events_*` with `event_name` and `user_pseudo_id`; SQL or dbt files named `*retention*`, `*cohort*`, `dau`, `mau`, `first_seen`.
- Red flags in event properties: `email`, `phone`, `name`, free-text fields, message bodies, precise `latitude`/`longitude`, health or medication terms.

**Questions the auditor must answer (each with evidence)**
1. What is the core action, and is there an event that fires when it is completed (not started)?
2. Which retention definition does the dashboard use (event, mode "on day N" or unbounded, interval), and does the interval match natural frequency?
3. What do the last 6-12 cohort curves look like: still falling, flat, or smiling? At what level do they flatten?
4. What share of sessions start from a notification, and does that share fall as cohorts age?
5. Is there an activation candidate, and was it ever tested by randomly raising it?
6. Which experiments ran in the last quarter, with which primary metric, guardrails, duration and sample size? Was an SRM check done?
7. Is there a long-term holdout for notifications or other engagement levers? How big and how old?
8. Which guardrails are monitored: notification disables, uninstalls, ratings, complaints, refunds, late-night use?
9. Does analytics start only after consent where consent is required, and can the user withdraw it in the app?
10. Which third parties receive events, and do any events carry personal or sensitive data?
11. Are minors or vulnerable users in the audience, and are engagement experiments run on them?

## Scoring rubric (0-3)

- **0:** No analytics on the core action; success is read from downloads, installs or app opens; no cohorts; no experiments. Or: tracking starts without required consent, or events carry personal or sensitive data to third parties.
- **1:** An analytics SDK logs screens and opens. Retention is measured on app open or with an undocumented mode. Tests are run ad hoc, read after a few days, with no guardrails. Consent or privacy disclosures are incomplete.
- **2:** A core-action event exists; cohort retention is read at natural frequency (D1/D7/D30 or W1/W4) with a stated mode; tests have a pre-set primary metric, a power estimate and at least opt-out and uninstall guardrails; consent gating and an event allowlist exist. Missing: long-term holdouts, novelty checks, habit proxies.
- **3:** Everything in 2, plus: a user-state growth model with CURR-style rates; long-term holdouts for notifications and major engagement levers; novelty checks by day since exposure; SRM checks; guardrails include satisfaction and, where relevant, minors' safeguards; privacy by design (no personal data in events, retention limits, aggregated reporting) that matches the store disclosures.

## Design moves

Ranked by strength of evidence. These are measurement moves; the levers themselves live in files 01-06.

1. **Randomize at user level, pre-register one primary metric and named guardrails, and check power and sample ratio.** Why: randomization is what establishes cause [22]; guardrails stop a win on one metric from hiding a loss elsewhere [23]. Example: Bing's +12% revenue change came without significant harm to key user-experience metrics and was replicated multiple times [22]. Cost: needs thousands of users [22]; small apps will detect only large effects (MSN could detect 7.8%, not 0.5%) [23].
2. **Keep long-term holdouts for notifications and any engagement lever.** Why: short-term and long-term effects can have opposite signs [26][27][30]. Example: Facebook's year-long notification holdout [27]; Duolingo's ongoing 5% random-template holdout [47]. Cost: holdout users get the older experience; a reduced-notification holdout may lose short-term visits [27].
3. **Check novelty and primacy before shipping.** Why: effects can exist only on first exposure [23]. How: plot the treatment effect by day since exposure and by first versus later visits, or use a difference-in-differences estimate [24]. Cost: longer tests.
4. **Define retention on the core action at natural frequency and read it by cohort.** Why: app opens overstate value; the right interval avoids false alarms [3][6]. Example: rides completed for ride-hailing, messages written or read for messaging [3]. Cost: retained numbers look lower than an app-open metric.
5. **Model user states and their transition rates (Duolingo's CURR model).** Why: shows which rate moves DAU most [17][18]. Example: CURR focus at Duolingo, with CURR +21% and DAU 4.5x reported [17]. Cost: averages hide segments; correlations in the model still need A/B tests [18].
6. **Find an activation metric by regression, then test it.** Why: gives the team one early target [19]. Example: Facebook's friend threshold [3][20]; TikTok's first-week video threshold [45]. Cost: easy to optimise a correlate (the Office 365 crash pattern) [22]; pushing users to a threshold can produce spammy invites or binge use.
7. **Measure habit, not just return.** Why: habit takes months and is measured by automaticity [1][2]. How: power-user curve L7/L28 [15], share of unprompted sessions, retention during a notification holdout, and optionally an in-app question built from automaticity items such as "I do it without thinking" [1]. Evidence for these app proxies is thin; none were validated against automaticity in the sources I read. Cost: survey burden and response bias.
8. **Instrument privately by default.** Why: legal duties and store rules (see Guardrails), and smaller data is easier to secure. How: an event allowlist tied to named metrics, pseudonymous IDs, no free text or personal data in properties, retention limits, and analytics that starts after consent where consent is required. Cost: less granular data; some vendor configuration.

## Guardrails

- **Measurement can itself cause harm.** Sending sensitive events to ad platforms is an enforcement target: the FTC fined GoodRx $1.5M (Feb 2023) under the Health Breach Notification Rule for sharing users' medications and conditions with Facebook, Google and others, and banned sharing health data for advertising [40].
- **Apple App Review Guidelines** [33]: 5.1.1(i) the privacy policy must identify the data collected and all its uses, and confirm that third parties such as analytics tools and SDKs give the same protection. 5.1.1(ii) "Apps that collect user or usage data must secure user consent for the collection, even if such data is considered to be anonymous", with an easy way to withdraw. 5.1.1(iii) collect only data required for the task. 5.1.2(i) tracking requires App Tracking Transparency permission, and apps may not require push, location or tracking to access functionality or rewards. 4.5.4 marketing pushes need explicit opt-in and an in-app opt-out. 5.1.4 apps primarily for kids should not include third-party analytics or advertising, except in limited cases that meet guideline 1.3.
- **Google Play Data safety** [34]: "collect" means sending data off the device, including through SDKs; analytics is a declared purpose; "App interactions" is a data type; data processed only on device is not collection; inaccuracies that are not corrected lead to policy enforcement such as blocked updates or removal.
- **GDPR / ePrivacy**: Art. 5(1)(b) purpose limitation, (c) data minimisation ("limited to what is necessary"), (e) storage limitation [35]. Storing or reading identifiers on the device falls under ePrivacy Art. 5(3); the CNIL exempts audience measurement from consent only if it is limited to measurement and A/B testing, not cross-checked with other data, limited to one publisher, IP-truncated, with trackers living at most 13 months, users informed and able to object [36]. The EDPB's Guidelines 2/2023 on the technical scope of Art. 5(3) (v2.0, listed 16 Oct 2024) address this scope; I did not read their text [37].
- **UK Age Appropriate Design Code** [38]: settings "high privacy" by default (standard 7); collect and keep only the minimum personal data (standard 8); no nudges toward giving unnecessary data (standard 13).
- **EU DSA Art. 28 guidelines (14 Jul 2025)** [39]: for minors, disable streaks, read receipts, autoplay and push notifications by default and remove persuasive design aimed mainly at engagement. An experiment that switches these on for minors in the EU runs against that guidance.
- **US**: FTC Act Section 5 and the Health Breach Notification Rule [40]; COPPA for under-13s, which Apple's 5.1.4 cites [33]. State laws on minors' feeds were not verified here; see the guardrails file.
- **Choosing the metric is an ethical choice.** Time in app and DAU reward compulsive use as much as value. Do not use time spent as the primary metric for children or other vulnerable users; pair any engagement metric with a satisfaction or "time well spent" measure and with notification-disable and complaint guardrails. Stop a test when a guardrail degrades, even if the primary metric rises.
- **When not to measure.** Do not log message content, precise location, health details or contacts unless a feature needs them; do not link analytics to advertising IDs without ATT; do not keep raw event data longer than the analysis needs.

## Measuring it

**Primary metric.** Retention on the core action at natural frequency (daily apps: D7 and D30 in "on day N" mode; weekly apps: W1 and W4), read by cohort. Mature apps add current-user retention (CURR-style: share of current users still current the next day or week) [18].

**Guardrail metrics.** Notification disable rate per 1,000 sends and push opt-in rate (OneSignal's 2024 opt-in figures run from 20.6% to 56.7% by category and platform, as context) [9]; unsubscribe and spam-report rate [28]; uninstall rate; store rating and review sentiment; support tickets and refunds; crash rate; share of sessions after midnight; satisfaction survey. No published benchmark for disable or uninstall rates was found; compare arms against each other.

**Metrics menu by law**

| Law | Events to log (suggested names) | Metric | What good looks like |
|---|---|---|---|
| 1. Itch (triggers) | `notification_sent` (server; `category`, `template_id`), `notification_opened`, `push_permission_result`, `notification_settings_changed`, `app_open` with `source` = push / organic / widget / deeplink | Sessions per 1,000 sends; disable rate per 1,000 sends; unprompted-session share by cohort age | Unprompted share rises as cohorts age; disables flat or falling in a volume test [27][30] |
| 2. Lazy Thumb (ability) | `core_action_started`, `core_action_completed` (`duration_ms`, `steps`, `input_method`), `core_action_failed` (`error`) | Completion rate; median time from open to completion; time from install to first completion | Shorter time and higher completion with D7 on the core action up in an A/B test [43] |
| 3. Paved Path (defaults) | `default_applied` (`setting`, `value`), `setting_changed` (`from_default`), `setting_reverted` | Keep rate; reversal within 7 days; complaints | High keep rate with low reversal and no rise in complaints or opt-outs |
| 4. Slot Machine (variable rewards) | `reward_shown` (`reward_type`, `schedule` fixed / variable, `value`), `reward_claimed`, `purchase` | Return within 24 h after a reward; spend per user; refund rate | Retention up without a rise in spend concentration, refunds or minors' spend |
| 5. Bottomless Pit (stopping cues) | `session_start`, `session_end` (`end_reason`), `content_viewed` (`position`), `break_prompt_shown`, `break_prompt_accepted` | Session-length distribution; sessions over 60 min; after-midnight share; satisfaction | Retention holds while long and late sessions do not grow |
| 6. Piggy Bank (stored value) | `item_saved`, `progress_milestone`, `data_export_requested`, `account_deletion_requested` | Stored-value accumulation; retention by randomized personalization arm; export and deletion completion | Retention gain in a randomized test (not just a correlation with stored value); export and deletion work |

Name events as object_action in snake_case and keep properties free of personal data.

**Experiment template**

1. *Hypothesis:* "Changing X (law N) raises primary metric Y by at least Z% relative, without harming guardrails G."
2. *Unit and population:* users, randomized at first eligibility; new installs only for onboarding changes; a cluster unit for social features [22].
3. *Arms:* control, treatment, and for engagement levers a reduced-intensity arm (fewer notifications, no streak) as the ethical benchmark.
4. *Primary metric and minimum detectable effect:* one metric, defined in writing (event, mode, interval); 80% power for primary and guardrail metrics [23]; plan for relative effects of about 0.2-3.3% [30][43][47].
5. *Guardrails and stop rules:* list each with a threshold set before launch; stop on any significant degradation.
6. *Duration:* at least two full weekly cycles, read at D14 or later; for notification, reward and feed changes, months. Google's long-term treatments ran about three months [26]; Facebook's notification holdout about a year [27].
7. *Validity checks:* SRM test before reading results [23][25]; segments defined only by pre-treatment attributes [23]; correction for multiple segments [23].
8. *Novelty check:* effect by day since exposure and first versus later sessions [23][24].
9. *Long-term holdout:* after shipping, keep about 5% of users (or 5% of sends, as Duolingo did [47]) on the old experience for at least a quarter; the length is a judgment call, and Google's long-term treatments ran about three months [26].
10. *Ethics and privacy review:* minors and vulnerable users excluded or protected [39]; data collected only for the named metrics [35].
11. *Decision and record:* ship, iterate or kill; write down the effect with its confidence interval and the guardrail results.

## Sources

1. Lally P, van Jaarsveld CHM, Potts HWW, Wardle J. How are habits formed: modelling habit formation in the real world. Eur J Soc Psychol 2010;40(6):998-1009. https://doi.org/10.1002/ejsp.674 (read via BPS Research Digest: https://bps.org.uk/research-digest/how-form-habit)
2. Singh B, Murphy A, Maher C, Smith AE. Time to form a habit: a systematic review and meta-analysis of health behaviour habit formation and its determinants. Healthcare (Basel) 2024;12(23):2488. https://doi.org/10.3390/healthcare12232488 (PubMed 39685110; UniSA release: https://www.eurekalert.org/news-releases/1071242)
3. Sequoia Capital Data Science (Cuffe J, Narayan A, Narayanan C, Wadhar H, Wang J). Retention. Undated. https://articles.sequoiacap.com/retention
4. Amplitude. Product benchmarks (2026 edition page). https://amplitude.com/benchmarks
5. Amplitude. What is the 7% retention rule? 30 Sep 2025. https://amplitude.com/blog/7-percent-retention-rule
6. Amplitude. Use retention curves to forecast long-term engagement. https://amplitude.com/explore/analytics/retention-curve
7. Mixpanel Docs. Retention report. https://docs.mixpanel.com/docs/reports/retention
8. Mixpanel. 2026 State of Digital Analytics. https://mixpanel.com/content/benchmarks-2026 ; and 16 digital analytics facts: https://mixpanel.com/blog/digital-analytics-facts/
9. OneSignal. Must-know mobile app benchmarks of 2024. 17 Sep 2024. https://onesignal.com/mobile-app-benchmarks-2024
10. Adjust. The gaming app insights report 2026. https://a.storyblok.com/f/47007/x/20551740ee/gaming-app-insights-report-2026.pdf
11. Adjust. What makes a good retention rate? (search-level; page returned 429). https://www.adjust.com/blog/what-makes-a-good-retention-rate/
12. AppsFlyer. App retention benchmarks report, 2025 edition (Q3 2024 data; search-level, page since retired). https://www.appsflyer.com/resources/reports/app-retention-benchmarks/
13. GameDev Reports. Sensor Tower: The state of the mobile market in 2026. https://gamedevreports.substack.com/p/sensor-tower-the-state-of-the-mobile
14. Kim B. Do you have lightning in a bottle? How to benchmark your social app. a16z, 3 Mar 2023. https://a16z.com/do-you-have-lightning-in-a-bottle-how-to-benchmark-your-social-app/
15. Jin L, Chen A. The power user curve. a16z, 6 Aug 2018. https://a16z.com/the-power-user-curve-the-best-way-to-understand-your-most-engaged-users/
16. Rachitsky L (with Winters C). What is good retention? Lenny's Newsletter, 9 Jun 2020. https://www.lennysnewsletter.com/p/what-is-good-retention-issue-29
17. Mazal J. How Duolingo reignited user growth. Lenny's Newsletter, 28 Feb 2023. https://www.lennysnewsletter.com/p/how-duolingo-reignited-user-growth
18. Gustafson E. Meaningful metrics: how data sharpened the focus of product teams. Duolingo Blog, 17 Feb 2023. https://blog.duolingo.com/growth-model-duolingo/
19. Chen A. My Quora answer to "How do you find insights like Facebook's 7 friends in 10 days to grow your product faster?" c. 2013. https://andrewchen.com/my-quora-answer-to-how-do-you-find-insights-like-facebooks-7-friends-in-10-days-to-grow-your-product-faster/
20. Growth Talent. Naomi Gleit on Meta's early growth playbook. https://www.growthtalent.org/insights/naomi-gleit-on-meta-s-early-growth-playbook-and-the-power-of-disagre
21. Palihapitiya C. How we put Facebook on the path to 1 billion users. Growth Hackers Conference talk, uploaded 9 Jan 2013 (not viewed; search-level).
22. Kohavi R, Tang D, Xu Y. Trustworthy Online Controlled Experiments: A Practical Guide to A/B Testing. Cambridge University Press, 2020. Chapter 1 excerpt: https://assets.cambridge.org/97811087/24265/excerpt/9781108724265_excerpt.pdf
23. Dmitriev P, Gupta S, Kim DW, Vaz G. A dirty dozen: twelve common metric interpretation pitfalls in online controlled experiments. KDD 2017:1427-1436. https://doi.org/10.1145/3097983.3098024 (PDF: https://www.microsoft.com/en-us/research/uploads/prod/2020/08/2017-08-KDDMetricInterpretationPitfalls.pdf)
24. Sadeghi S, Gupta S, Gramatovici S, Lu J, Ai H, Zhang R. Novelty and primacy: a long-term estimator for online experiments. arXiv:2102.12893, 2021. https://arxiv.org/abs/2102.12893
25. Fabijan A, Gupchup J, Gupta S, Omhover J, Qin W, Vermeer L, Dmitriev P. Diagnosing sample ratio mismatch in online controlled experiments: a taxonomy and rules of thumb for practitioners. KDD 2019:2156-2164. https://doi.org/10.1145/3292500.3330722 (summary: https://www.lukasvermeer.nl/publications/papers/2019/07/25/diagnosing-sample-ratio-mismatch-in-online-controlled-experiments.html ; 6% figure from Microsoft ExP, "Diagnosing sample ratio mismatch in A/B testing", 14 Sep 2020: https://www.microsoft.com/en-us/research/articles/diagnosing-sample-ratio-mismatch-in-a-b-testing/)
26. Hohnhold H, O'Brien D, Tang D. Focus on the long-term: it's better for users and business. KDD 2015. https://research.google/pubs/pub43887/ ; authors' summary: https://www.unofficialgoogledatascience.com/2015/10/experiment-design-and-modeling-for-long.html
27. Analytics at Meta. Notifications: why less is more — how Facebook has been increasing both user satisfaction and app usage. Medium, c. Dec 2022, date not confirmed (403 on fetch; repost dated 2 Jan 2023; read via search results and a repost: https://exde601e.blogspot.com/2023/01/notifications-why-less-is-more.html). https://medium.com/@AnalyticsAtMeta/notifications-why-less-is-more-how-facebook-has-been-increasing-both-user-satisfaction-and-app-9463f7325e7d
28. Gupta R. Less is more: optimizing email volume, part 1. LinkedIn Engineering. https://www.linkedin.com/blog/engineering/archive/less-is-more-optimizing-email-volume-part-1 ; Gupta R, Liang G, Tseng H-P, Holur Vijay RK, Chen X, Rosales R. Email volume optimization at LinkedIn. KDD 2016:97-106. https://doi.org/10.1145/2939672.2939692
29. Gao Y, Gupta V, Yan J, Shi C, Tao Z, Xiao PJ, Wang C, Yu S, Rosales R, Muralidharan A, Chatterjee S. Near real-time optimization of activity-based notifications. KDD 2018:283-292. https://doi.org/10.1145/3219819.3219880 (abstract via Semantic Scholar)
30. Prabhakar P, Yuan Y, Yang G, Sun W, Muralidharan A. Multi-objective optimization of notifications using offline reinforcement learning. arXiv:2207.03029, 2022. https://arxiv.org/abs/2207.03029
31. Yuan Y, Zhang J, Chatterjee S, Yu S, Rosales R. A state transition model for mobile notifications via survival analysis. WSDM 2019:123-131. https://doi.org/10.1145/3289600.3290981 (search-level; arXiv:2207.03099)
32. Zhao B, Narita K, Orten B, Egan J. Notification volume control and optimization system at Pinterest. KDD 2018:1012-1020. https://doi.org/10.1145/3219819.3219906 (abstract via Semantic Scholar)
33. Apple. App Review Guidelines, sections 4.5.4, 5.1.1, 5.1.2, 5.1.4 (read Nov 2026). https://developer.apple.com/app-store/review/guidelines/
34. Google Play Console Help. Provide information for Google Play's Data safety section. https://support.google.com/googleplay/android-developer/answer/10787469
35. GDPR Article 5. https://gdpr-info.eu/art-5-gdpr/
36. CNIL. Sheet n°16: Use analytics on your websites and applications. 11 Jun 2020. https://www.cnil.fr/en/sheet-ndeg16-use-analytics-your-websites-and-applications
37. EDPB. Guidelines 2/2023 on Technical Scope of Art. 5(3) of ePrivacy Directive, version 2.0 (listing page only). https://www.edpb.europa.eu/our-work-tools/our-documents/guidelines/guidelines-22023-technical-scope-art-53-eprivacy-directive_en
38. UK ICO. Age appropriate design: a code of practice for online services. https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/childrens-information/childrens-code-guidance-and-resources/age-appropriate-design-a-code-of-practice-for-online-services/
39. European Commission. Commission publishes guidelines on the protection of minors (DSA Art. 28). 14 Jul 2025. https://digital-strategy.ec.europa.eu/en/library/commission-publishes-guidelines-protection-minors
40. US FTC. FTC enforcement action to bar GoodRx from sharing consumers' sensitive health info for advertising. 1 Feb 2023. https://www.ftc.gov/news-events/news/press-releases/2023/02/ftc-enforcement-action-bar-goodrx-sharing-consumers-sensitive-health-info-advertising
41. Firebase. Configure Analytics data collection and usage (iOS). https://firebase.google.com/docs/analytics/configure-data-collection
42. React Native Firebase. Analytics usage. https://rnfirebase.io/analytics/usage
43. Yu A. Improving the streak: forming habits one lesson at a time. Duolingo Blog, 19 Nov 2020. https://blog.duolingo.com/improving-the-streak
44. Via file 02: Bort J. MyFitnessPal has acquired Cal AI. TechCrunch, 2 Mar 2026. https://techcrunch.com/?p=3098039 (not re-opened here)
45. Via file 04: Commonwealth of Kentucky v. TikTok Inc. et al., Scott Circuit Court No. 24-CI-00824, complaint filed 8 Oct 2024. https://www.iccl.ie/wp-content/uploads/2024/12/TikTok-Kentucky.pdf (not re-opened here)
46. Via file 06: Gomez-Uribe CA, Hunt N. The Netflix recommender system: algorithms, business value, and innovation. ACM TMIS 2015;6(4):13. https://doi.org/10.1145/2843948 (not re-opened here)
47. Yancey KP, Settles B. A sleeping, recovering bandit algorithm for optimizing recurring notifications. KDD 2020:3008-3016. https://doi.org/10.1145/3394486.3403351 (PDF read: https://research.duolingo.com/papers/yancey.kdd20.pdf)
48. The Behavioral Scientist. How long does it take to form a habit? What Lally et al. (2010) actually found. Secondary analysis of the paper's data. https://www.thebehavioralscientist.com/articles/how-long-to-form-a-habit
