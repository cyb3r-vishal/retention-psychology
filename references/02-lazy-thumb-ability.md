# 2. The Lazy Thumb — make the core action fast, obvious and cheap at the moment the user wants to do it

## The video's claims, checked

| Claim | Verdict | What the evidence says |
|---|---|---|
| Motivation rises and falls on its own; ease is the lever a designer controls (BJ Fogg, Stanford Behavior Design Lab). | Partly accurate | B=MAP is a conceptual model; the 2009 paper reports no empirical test [S1]. The best test found is cross-sectional: people high on both motivation and ability acted far more often, and high-ability-only people behaved like high-motivation-only people [S3]. Ease is necessary and rarely sufficient. |
| A tracker that needs scrolling, a menu and typing loses to Cal AI, where one photo logs a meal. | Partly accurate | Photo logging is real. In a 2026 NIH (NIDDK) test on photos of 102 standardized meals, four photo apps including Cal AI underestimated calories by roughly 250-345 kcal per meal, about a third (conference abstract, not yet peer reviewed) [S39]. Yazio, the comparison app, now markets itself as "AI Calorie Tracker" with a barcode scanner [S40]; search snippets cite Yazio release notes describing photo estimation, which the US listing I opened does not mention. |
| Cal AI reached 15 million downloads in two years. | Accurate (company-reported) | MyFitnessPal told TechCrunch: over 15M downloads and over $30M annual revenue in under two years; TechCrunch did not verify [S37]. The founder credits influencer marketing and paid ads as the main growth driver [S38], so the figure says nothing about ease by itself. |
| TikTok and Tinder are one swipe; Duolingo is one big tap. | Accurate as a description | True of the products. No public experiment isolates the swipe or tap as the cause of their retention. |
| Name the core action, count its steps, cut them to one. | Partly accurate | Removing steps raises completion in field experiments [S26][S27]. "One" is a heuristic: Duolingo reports a retention win, without numbers, from adding a required goal choice [S12]. |
| Make the core button the largest thing on screen. | Partly accurate | Fitts's law: larger and closer targets are hit faster [S14]. Gains flatten; one-handed thumb error rates stop improving above about 9.6 mm [S16]. Make it big enough and visually dominant; "largest" is optional. |
| Put it in the thumb's reach at the bottom of the screen. | Partly accurate | Hoober (2013 grip study) later captioned the thumb-sweep chart "well-known, but incorrect" and called his own oldest columns on the topic inaccurate: people prefer to look at and touch the center, where accuracy is best (about 7 mm center vs 12 mm corners) [S18][S19]. Bottom placement suits bars and primary buttons for one-handed use; center is also good. |
| About half of users use their phone one-handed. | Partly accurate | 49% of the 780 people Hoober saw touching their screens in 2013 held the phone in one hand (36% cradled, 15% two hands); grips changed every few seconds; the largest phone seen was a Galaxy Note 2 [S17]. Later Hoober data: fewer than 50% hold one-handed, about 75% touch with one thumb [S18]. |
| Counting the streak after one lesson instead of the full daily goal raised Duolingo retention 3.3%. | Accurate | Duolingo's 2020 A/B test: +3.3% (relative) Day-14 retention, +1% daily active learners, +10.5% share of daily learners on a streak; fewer learners reached their daily goal [S7]. |

## The science

**Mechanism.** Every action has a cost in time, money, physical effort, mental effort ("brain cycles"), social deviance and departure from routine; Fogg argues ease is set by whichever of these is scarcest at the moment of the prompt [S1]. When the cost falls below what the person's momentary motivation will pay, a prompt converts into action; otherwise the prompt is wasted. At the interface level, the costs are motor (Fitts's law: time to hit a target grows with distance and shrinks with target size [S14]), perceptual-cognitive (Hick-Hyman: decision time grows with the information in the choice [S13]) and latency (each wait trims repeat use [S28]). Small costs matter more than they look because they hit users who were only marginally motivated, and those users are the ones a retention curve loses first [S29]. Repetition of a cheap action in a stable context is how automaticity (habit) forms, slowly and with wide variation between people and behaviors [S5][S6].

**Key studies**

- *Fogg 2009* [S1]. Conceptual paper (Persuasive '09): behavior needs motivation, ability and a trigger at once; six simplicity factors; triggers as spark, facilitator, signal. The paper calls itself "an early way to share these ideas" with no data. Replication status: the model itself has not been experimentally tested as a whole; the site's claim of 1,900+ citing papers is citation count, not validation [S2].
- *Agha 2022* [S3]. Four secondary datasets (Nigeria health workers n=484, Pakistan men n=617, India women n=1,136, Nigeria young women n=618), three of four cross-sectional, motivation and ability single items in two of the four. High-motivation + high-ability vs low/low: adjusted odds ratios 7.9 to 35.3. Correlational, self-reported; the author calls for experimental tests. Shows ease and motivation work jointly.
- *Hollingsworth & Redden 2022* [S4]. RCT of a one-week Tiny Habits program, n=154, three arms. Gratitude score vs inactive control: d=0.85 after the program, d=0.78 at one month. 42% attrition by follow-up, higher in the Tiny Habits arms. No independent replication found. Fogg's weight-loss claims for Tiny Habits are anecdotal; no RCT of the method for weight was found in this research.
- *Choi, Laibson & Madrian 2006/2009* [S27]. Field evidence: "Quick Enrollment" (one checkbox with a preset contribution rate and allocation) tripled 401(k) participation among new hires at one firm at three months and raised it 10-20 percentage points among existing non-participants at two firms. Fits a large literature showing complexity deters action.
- *Bettinger, Long, Oreopoulos & Sanbonmatsu 2012* [S26]. Randomized field experiment with H&R Block tax clients: pre-filling and helping submit the FAFSA aid form raised college enrollment of dependent students by 8.1 percentage points (control 34.2%). Giving the same information without doing the form had no significant effect. The cleanest evidence that removing steps beats telling people why they should act.
- *Brutlag 2009, Google* [S28]. Server-side delays of 100-400 ms cut daily searches per user by 0.2-0.6% over 4-6 weeks; the 400 ms group still searched 0.21% less in the five weeks after the delay was removed. Company experiment, no significance values published.
- *Jachimowicz et al. 2019* [S30]. Meta-analysis of 58 default studies (n=73,675): d=0.68. Defaults work mainly through endorsement and endowment; ease of staying with the default was not a significant mechanism. A warning against attributing every "easy path" effect to effort.
- *DellaVigna & Linos 2022* [S31]. 126 RCTs by two government nudge units, 23 million people: average effect 1.4 percentage points (8% relative) against 8.7 points in academic journals; about 70% of the gap is publication selection. *Mertens et al. 2022* reported a pooled choice-architecture d=0.43; *Maier et al. 2022* found no evidence left after correcting for publication bias, and *Szaszi et al. 2022* estimated d=0.08-0.31 [S32]. Expect small real effects at scale.
- *Fitts 1954; MacKenzie 1992* [S14]. Movement time rises with the index of difficulty log2(2A/W); one of the most replicated laws in HCI. For fingers, *Bi, Li & Zhai 2013* (FFitts) add the finger's absolute imprecision [S15]; some later studies found FFitts no better than classic Fitts.
- *Parhi, Karlson & Bederson 2006* [S16]. Lab study of one-handed thumb use: speed improved with size; errors stopped differing above about 9.6 mm (single taps) and 7.7 mm (serial taps); recommended 9.2 mm and 9.6 mm. Platform guidance converges: Apple default 44x44 pt (minimum 28x28 pt) with about 12 pt padding around bezeled controls [S23]; Android 48x48 dp [S24]; WCAG 2.2 2.5.8 at least 24x24 CSS px (AA), 2.5.5 44x44 (AAA) [S25].
- *Hick 1952; Hyman 1953* [S13]. Choice reaction time grows with log2 of the number of equally likely alternatives. It does not hold for scanning an unordered list (time grows linearly) and weakens for familiar stimuli, so it supports "one obvious next action" more than "fewer menu items".
- *Scheibehenne et al. 2010; Chernev et al. 2015* [S33][S34]. Choice overload: mean effect near zero across 50 experiments (N=5,036), but real when choice sets are complex, tasks hard, preferences unclear or the goal is to pick quickly (99 observations, N=7,202).
- *Hoober 2013, 2017* [S17][S18][S19]. Street observation (1,333 observations, 780 touching the screen) plus 651 more in schools, offices and homes. Grips shift constantly; users favor the screen center; corner accuracy is worst; Hoober labels the thumb-sweep chart incorrect (no formal retraction). Observational, no task data.
- *Bergstrom-Lehtovirta & Oulasvirta 2014* [S20]; *Eardley et al. 2017* [S21]; *Le et al. 2018* [S22]. Lab work: the thumb's reachable area depends on screen size, hand size and grip; people shift grip, tilt and rotate the phone to reach distant targets; comfortable area and maximum reach measured across four phone sizes. Reach is a design input, with no fixed "zone".
- *Duolingo A/B tests* [S7][S8][S9][S10]. Streak counted after one lesson: +3.3% D14 retention. Letting learners equip two Streak Freezes: +0.38% daily active learners. Streak milestone animation: +1.7% D7 retention of new learners. Streak Wager: +14% D7. Weekend Amulet: +4% returned a week later. Company-reported relative lifts with no confidence intervals or peer review. Duolingo's former product lead attributes 4.5x DAU growth over four years to a 21% rise in current-user retention "together with our other successful bets", with no per-feature breakdown [S10]. Podcast show notes credit the team with 600+ streak experiments and call the first seven days the most fragile, without numbers; Jackson Shuttleworth's episode gives no figure for the one-lesson change [S11].
- *Chen / Quettra 2015* [S29]. Android usage data from about 125M devices: the average app lost 77% of daily users within three days of install, 90% within 30 days. Old data; it supports focusing on the first session.

**Boundary conditions**

- Ease alone does not form a habit. Reaching 95% of peak automaticity took a median of 66 days in Lally et al., ranging from 18 to 254 days, the long end projected beyond the 84-day study [S5]; gym habits took months while hospital handwashing took weeks [S6]. Complex behaviors need more than a short path.
- Lowering the bar for "done" trades depth for frequency: after the one-lesson change, fewer Duolingo learners reached their daily goal [S7]. Check that the minimal action still delivers the value the user came for.
- Some friction helps. Duolingo removed a preselected streak goal and forced a choice, "a lot of friction", and reports better retention for weeks (no numbers given) [S12]. Effort raises how much people value a result they complete (IKEA effect) [S35]. Commitment steps, confirmations and learning steps can be worth their cost.
- Frictionless risky actions cause harm: single-button purchases in Fortnite [S41], a 15-minute password window for children's in-app purchases [S42], and attention-driven herding by easy-trading retail investors, whose most-bought stocks had average 20-day abnormal returns of -4.7% (J Finance 2022) [S50].
- Ease that sacrifices accuracy erodes the value: photo calorie estimates ran about a third low [S39].
- Motor-law gains plateau: past roughly 9-10 mm, a bigger button buys little speed [S16]; past one clear primary action, removing choices buys little.
- Effects measured at scale are small (often 0.4-3% relative); one-off case studies inflate expectations [S31][S32].

## Finding it in an app (audit)

**In the running product**

- Fresh install to first completed core action: count taps, screens, text fields, permission dialogs, sign-up walls and paywalls; time it with a stopwatch on a real mid-range phone and on a slow network.
- Daily repeat of the core action for a returning user: from app icon (and from widget, notification, shortcut) to done. Count taps and seconds.
- Home screen: is the core action the visually dominant control, and is there one obvious next step? Note competing banners, upsells, modals.
- Hold the phone in one hand at the largest supported size: can the thumb reach the primary button, the tab bar, the back control and the dismiss buttons without regripping?
- What counts as "done" (streak, goal, check-in)? Read the copy and the success screen.
- Inputs: are there typed fields where a pick, a default, autofill, the camera, a barcode or a voice entry would do? Are keyboards matched to the field (numeric, email)?
- Waits: spinners or blank states longer than about half a second after a tap; whether the UI updates before the server confirms.
- The reverse paths: cancel subscription, delete account, withdraw consent, undo. Count their taps and compare with the forward path.

**In code (grep-able)**

Start by finding the core-action screen (grep the product's verb: `log`, `add`, `start`, `lesson`, `checkIn`, `record`) and the first-launch route, then check these per stack.

- *React Native / Expo*
  - Target size: `Pressable`, `TouchableOpacity`, `hitSlop`, `minHeight`; tappables styled with `height: 2[0-9]` or `width: 3[0-9]`.
  - Placement: `createBottomTabNavigator`, Expo Router `app/(tabs)/_layout.tsx` with `Tabs`, `position: 'absolute'` plus `bottom:`, `useSafeAreaInsets`.
  - Pre-value walls: `app/(onboarding)/`, `currentStep`, `steps.length`; `Redirect href="/sign-in"`, `if (!user)`; `requestPermissionsAsync`, `requestTrackingPermissionsAsync`, `Notifications.requestPermissionsAsync` inside root `_layout.tsx` or `App.tsx`; `Purchases.getOfferings`, `RevenueCatUI`, `Superwall` on first launch.
  - Input cost: count `TextInput`; check `keyboardType`, `autoComplete`, `textContentType="oneTimeCode"`; fast entry via `expo-image-picker`, `expo-camera` barcode scanning, `expo-quick-actions`.
  - Latency and feedback: `ActivityIndicator` after taps, `onMutate` (TanStack Query) or `useOptimistic`, `expo-haptics`.
  - "Done" threshold: `streak`, `dailyGoal`, `goalXp`, `isGoalMet`, `completedToday`.
- *SwiftUI / UIKit*
  - Target size: `.frame(minWidth: 44, minHeight: 44)`, `.contentShape(`, `.controlSize(.large)`, `.buttonStyle(.borderedProminent)`, overrides of `point(inside:with:)`.
  - Placement: `.safeAreaInset(edge: .bottom)`, `ToolbarItem(placement: .bottomBar)`, `TabView`, `UITabBarController`.
  - Pre-value walls: `@AppStorage("hasCompletedOnboarding")`, `fullScreenCover`; launch-time `UNUserNotificationCenter.current().requestAuthorization`, `ATTrackingManager.requestTrackingAuthorization`, `AVCaptureDevice.requestAccess`, `requestWhenInUseAuthorization`; `SignInWithAppleButton`, `ASAuthorizationController`.
  - Input cost and entry points: `.textContentType(.oneTimeCode)`, `@FocusState`; `WidgetKit`, `Button(intent:)`, `AppShortcutsProvider`, `UIApplicationShortcutItem`, `ActivityKit`.
  - Feedback and money: `.sensoryFeedback`, `UIImpactFeedbackGenerator`; `Product.purchase()`, `SubscriptionStoreView`, `.manageSubscriptionsSheet`.
- *Android (Kotlin, Compose)*
  - Target size: `minimumInteractiveComponentSize()`, `sizeIn(minWidth = 48.dp`, small `Modifier.size(` on a `clickable`, `TouchDelegate` (Views).
  - Placement: `Scaffold(bottomBar =`, `floatingActionButton =`, `NavigationBar`, `BottomAppBar`, `ExtendedFloatingActionButton`, `ModalBottomSheet`.
  - Pre-value walls: `RequestPermission()`, `POST_NOTIFICATIONS` requested at launch; `CredentialManager`, `GetGoogleIdOption`; `SmsRetriever` for code autofill.
  - Entry points and money: `ShortcutManagerCompat`, `res/xml/shortcuts.xml`, `GlanceAppWidget`, `TileService`; `BillingClient.launchBillingFlow`.
  - Tests: `assertHeightIsAtLeast(48.dp)`, Espresso `AccessibilityChecks.enable()`.
- *Flutter*
  - Target size: `MaterialTapTargetSize.shrinkWrap` (shrinks below 48), `VisualDensity.compact`, `kMinInteractiveDimension`, `IconButton(constraints:`, `GestureDetector` around a small `SizedBox`.
  - Placement: `Scaffold(bottomNavigationBar:`, `NavigationBar`, `FloatingActionButton`, `persistentFooterButtons`.
  - Pre-value walls and entry: `permission_handler` `.request()` in `main()` or the first route; `quick_actions`, `home_widget`, `image_picker`, `mobile_scanner`.
  - Tests: `meetsGuideline(androidTapTargetGuideline)`, `meetsGuideline(iOSTapTargetGuideline)`.
- *Web*
  - Target size and placement: `min-height: 44px`, `@media (pointer: coarse)`, `touch-action: manipulation`, `position: fixed; bottom: 0`, `env(safe-area-inset-bottom)`.
  - Input cost: `autocomplete="email|one-time-code|cc-number"`, `inputmode="numeric"`, count of `required` per form; passkeys `navigator.credentials.get`; `new PaymentRequest`.
  - Walls and latency: route guards forcing `/signup` before content; spinner and skeleton components; INP in Core Web Vitals reports; a linter rule for WCAG 2.5.8 target size (axe-core has one in recent versions; confirm yours).

**Questions the auditor must answer (cite screen, file or metric for each)**

1. What is the single core action, in the user's words, and where does it start?
2. How many taps, fields and seconds from cold launch to done, for a new user and for a returning user?
3. What stands between install and first value: account creation, permission prompts, a paywall, a tutorial? Which of these could move after first value?
4. Is the core control at least 44 pt / 48 dp / 44 CSS px with spacing, reachable one-handed on the largest supported phone, and visually dominant?
5. How many competing calls to action share the screen with it?
6. What counts as "done" for streaks or goals, and does that minimum still deliver real value?
7. Which slow steps (network waits, typed entry) could be optimistic, cached, pre-filled or captured by camera or voice?
8. Are any easy actions risky (purchases, sends, deletes, trades, posts by minors), and do they have confirmation or undo?
9. Are cancel, unsubscribe, delete account and withdraw consent as short as their forward paths?
10. Does the app measure time-to-first-action and activation rate today? Where?

## Scoring rubric (0-3)

- **0**: The core action is unclear or buried (menu, tab, or more than three screens from launch); new users hit sign-up, several permission prompts or a paywall before any value; tappables under 44 pt / 48 dp; multi-second waits with blank screens; or easy risky actions with no confirmation.
- **1**: The core action is identifiable but costs several screens or typed fields; the home screen has competing calls to action; one or two of: an undersized or hard-to-reach primary control, a pre-value wall, unmatched keyboards, spinners after each tap.
- **2**: The core action is the dominant control on the home screen and takes one to three taps for a returning user; targets meet platform sizes; walls deferred or minimal; "done" is set at a realistic minimum; reverse paths are reasonable. Gaps: no fast entry points, little instrumentation, or latency unmeasured.
- **3**: All of level 2, plus: measured time-to-first-action and activation; at least one shortcut entry (widget, quick action, notification action, deep link); optimistic UI or sub-second response; risky actions guarded and reversible; cancellation, deletion and consent withdrawal as easy as signing up; ease changes have been A/B tested with guardrail metrics.

## Design moves

Ranked by strength of evidence.

1. **Do the work for the user: remove steps, pre-fill, split the decision from the details.** Why: field RCTs show completion jumps when a form is pre-filled or a decision reduced to one preset choice [S26][S27]; Sunstein's "sludge audit" (list every hour and step a process demands, then justify each) is the matching review method [S36]. Example: Quick Enrollment's one-checkbox 401(k) sign-up; a log screen that pre-fills yesterday's meal or the last workout. Cost/risk: presets carry endorsement [S30], so choose them in the user's interest; pre-filled data can be wrong and must be editable.
2. **Cut latency and show results before the server answers.** Why: 100-400 ms delays cut repeat use, and the damage outlasted the delay [S28]. Example: optimistic check-off of a habit, cached home feed. Cost: rollback logic when the write fails; never fake confirmation of payments.
3. **Set "done" at the smallest unit that still delivers value, and show stretch goals separately.** Why: Duolingo's one-lesson streak raised D14 retention 3.3% [S7]; lower thresholds make consistency possible, which habit formation needs [S5]. Cost: fewer people reach the bigger goal [S7]; a trivial "done" can hollow out the product.
4. **Size and space targets to platform minimums; make whole rows tappable.** Why: Fitts's law and thumb studies [S14][S16]; Apple 44 pt, Android 48 dp, WCAG 2.5.8 [S23][S24][S25]; Hoober: center 7 mm, corners 12 mm, design 20% larger for bad conditions [S19]. Example: full-width primary button with 12 pt padding. Cost: screen space; link to retention is indirect (fewer errors and rage taps).
5. **Make one next action obvious; demote the rest.** Why: Hick-Hyman for known choices [S13]; overload appears with complex sets and unclear preferences [S34]. Example: Duolingo highlights the next lesson; a single "Log meal" button over a grid of options. Cost: hides breadth; power users need a route to everything else.
6. **Place primary controls where thumbs and eyes both work: lower-middle for the main button, bottom bars for navigation, nothing critical in top corners.** Why: center bias and corner inaccuracy [S18][S19]; reach depends on grip and phone size [S20][S22]. Cost: conflicts with platform conventions (iOS back button top-left); test on the largest phone.
7. **Move sign-up, permissions and paywall after first value.** Why: most users who leave do so in the first three days [S29]; Apple asks apps without significant account features to work without login (5.1.1(v)) [S48]. Example: let a user finish one lesson or log one meal as a guest, then offer to save. Evidence is practitioner data, weak causal. Cost: guest data migration, fewer early sign-ups.
8. **Swap typing for capture: camera, barcode, voice, recent items.** Why: removes the scarcest resource, attention and time [S1]. Example: Cal AI photo logging; barcode scanners in Yazio and others [S40]. Cost: accuracy; photo estimates ran about a third low [S39]. Show the estimate and make correction one tap.
9. **Add entry points outside the app: widgets, quick actions, notification actions, Live Activities, Control Center or Quick Settings tiles.** Evidence weak: a former Duolingo employee's thread describes widget work but gives no numbers [S12]. Cost: build and maintenance per platform.

## Guardrails

- **Symmetry rule.** Anything made easy to start must be equally easy to stop. GDPR Art. 7(3): withdrawing consent must be as easy as giving it [S46]. DSA Art. 25 bars online platforms from interface design that deceives, manipulates or impairs free decisions, and lists "making the procedure for terminating a service more difficult than subscribing to it" among practices the Commission may address in guidelines (Art. 25(3)(c)) [S45]. Amazon paid $2.5B (Sept 2025) to settle FTC claims over easy Prime sign-up and a hard cancellation flow nicknamed "Iliad" [S43]. The FTC's Click-to-Cancel rule was vacated on procedural grounds on 8 July 2025, but ROSCA, the Telemarketing Sales Rule, Section 5 and state auto-renewal laws still apply [S44]; the pre-2024 Negative Option Rule and California's auto-renewal update (effective 1 July 2025) also apply, though S44 does not state these, so confirm. Federal changes after mid-2025 were not re-checked.
- **Purchases.** One-press charges are an enforcement target: Epic paid $245M in refunds after the FTC found its "counterintuitive, inconsistent, and confusing button configuration" charged players on a single press, including children [S41]; Apple refunded at least $32.5M (2014) for a 15-minute window in which children could buy without a fresh password [S42]. Apple App Review 3.1.2(a) removes apps that trick users into subscriptions or use bait-and-switch, and 3.1.2(c) requires clearly describing what the user gets before subscribing [S48]. Google Play's Subscriptions policy bans "Multiple screens in the purchase flow that lead users into accidentally clicking the subscribe button" and requires an easy online cancellation method [S49].
- **Consent and data.** Do not make the low-privacy option one tap and the private option six: Apple 5.1.1(iv) forbids manipulating or tricking people into unnecessary data access [S48]; the UK Age Appropriate Design Code, standard 13, bars nudges that lead children to share more data or weaken privacy and uses exactly the one-click versus six-click example [S47]. Apple 5.1.1(v): account creation requires in-app account deletion [S48].
- **Minors and vulnerable users.** Apple Kids Category (1.3): no purchasing or links out except behind a parental gate [S48]. For gambling-like, trading, spending, dieting or self-harm-adjacent actions, ease amplifies impulsive and attention-driven behavior [S50]; add confirmation, cooling-off or limits there.
- **When to leave friction in.** Irreversible actions (delete, send money, post publicly), purchases, health data that must be accurate, and decisions where a moment of thought protects the user. Keep undo for everything easy. Ease should serve the user's stated goal; if a change raises usage while users' own outcomes (learning, accuracy, spending they regret) worsen, roll it back.

## Measuring it

- **Primary metric:** activation rate, the share of new users who complete the core action in their first session (or day), plus median time and taps to first core action. For returning users: core-action completions per active day.
- **Retention readout:** D1, D7 and D14 retention on the core action (Duolingo used D14 [S7]); D30 for habit products.
- **Guardrail metrics:** undo, edit and delete-within-seconds rates (accidental actions); refunds, chargebacks and support tickets for purchase flows; accuracy or quality of the outcome (logged vs verified values, lessons with goal reached [S7]); crash and error rates; notification opt-outs and uninstalls; cancellation completion time; accessibility checks (target sizes, VoiceOver/TalkBack labels).
- **Experiment design:** user-level randomized A/B test; for onboarding changes, randomize new installs only. Run at least two full weeks so weekly cycles average out, and read retention at D14 or later. Size the test for small lifts: at-scale behavioral effects average around 1.4 percentage points [S31] and Duolingo's wins were 0.4-3.3% relative [S7][S8], so pre-register the metric and minimum detectable effect. Watch for novelty and learning effects by comparing week 1 with weeks 2-3 of exposure (Google saw the latency effect grow over time and persist after removal [S28]); keep a long-term holdout (for example 5% for a quarter) for major ease changes. Report relative and absolute lifts with confidence intervals.

## Sources

1. Fogg BJ. A behavior model for persuasive design. Persuasive '09, Article 40, ACM, 2009. https://doi.org/10.1145/1541948.1541999 (full text read via https://www.slideshare.net/slideshow/fogg-behavior-model/32526643)
2. Fogg Behavior Model site. https://behaviormodel.org/
3. Agha S. Use of a practitioner-friendly behavior model to identify factors associated with COVID-19 vaccination and other behaviors. Vaccines 2022;10(8):1261. https://pmc.ncbi.nlm.nih.gov/articles/PMC9414643
4. Hollingsworth JC, Redden DT. Tiny Habits for Gratitude: implications for healthcare education stakeholders. Front Public Health 2022. https://doi.org/10.3389/fpubh.2022.866992
5. Lally P, van Jaarsveld CHM, Potts HWW, Wardle J. How are habits formed: modelling habit formation in the real world. Eur J Soc Psychol 2010;40(6):998-1009. https://doi.org/10.1002/ejsp.674 (findings as summarized by UCL: https://www.ucl.ac.uk/news/2009/aug/how-long-does-it-take-form-habit)
6. Buyalskaya A, Ho H, Milkman KL, Li X, Duckworth AL, Camerer C. What can machine learning teach us about habit formation? Evidence from exercise and hygiene. PNAS 2023;120(17). https://doi.org/10.1073/pnas.2216115120
7. Yu A. Improving the streak: forming habits one lesson at a time. Duolingo Blog, 19 Nov 2020. https://blog.duolingo.com/improving-the-streak
8. Mansur O. The habit-building research behind your Duolingo streak. Duolingo Blog, 31 Jan 2022. https://blog.duolingo.com/how-duolingo-streak-builds-habit
9. Loh KH. How streaks keep Duolingo learners committed to their language goals. Duolingo Blog, 10 May 2017. https://blog.duolingo.com/how-streaks-keep-duolingo-learners-committed-to-their-language-goals
10. Mazal J. How Duolingo reignited user growth. Lenny's Newsletter. https://www.lennysnewsletter.com/p/how-duolingo-reignited-user-growth
11. Lenny's Podcast with Jackson Shuttleworth. Behind the product: Duolingo streaks. 15 Dec 2024. https://www.lennysnewsletter.com/p/behind-the-product-duolingo-streaks
12. Abouelatta A. Threads on Duolingo retention experiments, 21 Nov 2022 and 6 Feb 2023. https://threadreaderapp.com/thread/1594707015032455168.html
13. Hick WE. On the rate of gain of information. Q J Exp Psychol 1952;4(1):11-26. Hyman R. Stimulus information as a determinant of reaction time. J Exp Psychol 1953;45(3):188-196. Summary and limits: https://en.wikipedia.org/wiki/Hick%27s_law
14. Fitts PM. The information capacity of the human motor system in controlling the amplitude of movement. J Exp Psychol 1954;47:381-391. MacKenzie IS. Fitts' law as a research and design tool in human-computer interaction. Hum-Comput Interact 1992;7:91-139. https://www.yorku.ca/mack/hci1992.html
15. Bi X, Li Y, Zhai S. FFitts law: modeling finger touch with Fitts' law. CHI 2013. https://research.google/pubs/pub41645/
16. Parhi P, Karlson AK, Bederson BB. Target size study for one-handed thumb use on small touchscreen devices. MobileHCI 2006:203-210. https://doi.org/10.1145/1152215.1152260
17. Hoober S. How do users really hold mobile devices? UXmatters, 18 Feb 2013. https://www.uxmatters.com/mt/archives/2013/02/how-do-users-really-hold-mobile-devices.php
18. Hoober S. Design for fingers, touch, and people, Part 1. UXmatters, Mar 2017. https://www.uxmatters.com/mt/archives/2017/03/design-for-fingers-touch-and-people-part-1.php
19. Hoober S. Design for fingers, touch, and people, Part 3. UXmatters, Jul 2017. https://www.uxmatters.com/mt/archives/2017/07/design-for-fingers-touch-and-people-part-3.php
20. Bergstrom-Lehtovirta J, Oulasvirta A. Modeling the functional area of the thumb on mobile touchscreen surfaces. CHI 2014:1991-2000. https://doi.org/10.1145/2556288.2557354
21. Eardley R, Roudaut A, Gill S, Thompson SJ. Understanding grip shifts: how form factors impact hand movements on mobile phones. CHI 2017:4680-4691. https://doi.org/10.1145/3025453.3025835
22. Le HV, Mayer S, Bader P, Henze N. Fingers' range and comfortable area for one-handed smartphone interaction beyond the touchscreen. CHI 2018. https://doi.org/10.1145/3173574.3173605
23. Apple Human Interface Guidelines: Accessibility (control size table and spacing). https://developer.apple.com/design/human-interface-guidelines/accessibility
24. Android Developers. Make apps more accessible: use large, simple controls. https://developer.android.com/guide/topics/ui/accessibility/apps
25. W3C. Understanding SC 2.5.8 Target Size (Minimum), WCAG 2.2. https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html
26. Bettinger EP, Long BT, Oreopoulos P, Sanbonmatsu L. The role of application assistance and information in college decisions: results from the H&R Block FAFSA experiment. Q J Econ 2012;127(3):1205-1242. Summary: https://www.povertyactionlab.org/evaluation/role-application-assistance-and-information-college-decisions-results-hr-block-fafsa
27. Choi JJ, Laibson D, Madrian BC. Reducing the complexity costs of 401(k) participation through Quick Enrollment. NBER WP 11979 (2006); in Developments in the Economics of Aging, 2009. https://www.nber.org/papers/w11979
28. Brutlag J. Speed matters. Google Research Blog, 23 Jun 2009. https://research.google/blog/speed-matters/
29. Chen A. New data shows losing 80% of mobile users is normal, and why the best apps do better. 2015. https://andrewchen.com/new-data-shows-why-losing-80-of-your-mobile-users-is-normal-and-that-the-best-apps-do-much-better/
30. Jachimowicz JM, Duncan S, Weber EU, Johnson EJ. When and why defaults influence decisions: a meta-analysis of default effects. Behav Public Policy 2019. https://doi.org/10.1017/bpp.2018.43
31. DellaVigna S, Linos E. RCTs to scale: comprehensive evidence from two nudge units. Econometrica 2022;90(1):81-116. https://www.nber.org/papers/w27594
32. Mertens S, Herberz M, Hahnel UJJ, Brosch T. The effectiveness of nudging: a meta-analysis of choice architecture interventions across behavioral domains. PNAS 2022. https://doi.org/10.1073/pnas.2107346118 ; Maier M et al. No evidence for nudging after adjusting for publication bias. PNAS 2022. https://pubmed.ncbi.nlm.nih.gov/35858389/ ; Szaszi B et al. No reason to expect large and consistent effects of nudge interventions. PNAS 2022. https://pmc.ncbi.nlm.nih.gov/articles/PMC9351519
33. Scheibehenne B, Greifeneder R, Todd PM. Can there ever be too many options? A meta-analytic review of choice overload. J Consum Res 2010;37(3):409-425. https://doi.org/10.1086/651235
34. Chernev A, Böckenholt U, Goodman J. Choice overload: a conceptual review and meta-analysis. J Consum Psychol 2015. https://www.kellogg.northwestern.edu/academics-research/research/detail/2015/when-product-assortment-leads-to-choice-overload-a-conceptual/
35. Norton MI, Mochon D, Ariely D. The IKEA effect: when labor leads to love. J Consum Psychol 2012;22(3):453-460. https://doi.org/10.1016/j.jcps.2011.08.002
36. Sunstein CR. Sludge and ordeals. Duke Law J 2019;68:1843-1883. https://scholarship.law.duke.edu/dlj/vol68/iss8/6
37. Bort J. MyFitnessPal has acquired Cal AI, the viral calorie app built by teens. TechCrunch, 2 Mar 2026. https://techcrunch.com/?p=3098039
38. Stojkov D. Cal AI founder Zach Yadegari breaks down the influencer playbook behind his app's growth. Net Influencer, 22 Oct 2026. https://www.netinfluencer.com/cal-ai-founder-zach-yadegari-breaks-down-the-influencer-playbook-behind-his-apps-growth/
39. ScienceDaily. Photo-based calorie-tracking apps tested (NUTRITION 2026 abstract, NIH). 26 Jul 2026. https://sciencedaily.com/releases/2026/07/260726015237.htm
40. YAZIO: AI Calorie Tracker, Apple App Store listing (accessed 27 Nov 2026). https://apps.apple.com/us/app/yazio-calorie-counter-app/id946099227
41. FTC. Fortnite video game maker Epic Games to pay more than half a billion dollars over FTC allegations. 19 Dec 2022. https://www.ftc.gov/news-events/news/press-releases/2022/12/fortnite-video-game-maker-epic-games-pay-more-half-billion-dollars-over-ftc-allegations
42. FTC. Apple Inc. will provide full consumer refunds of at least $32.5 million to settle FTC complaint it charged for kids' in-app purchases without parental consent. 15 Jan 2014. https://www.ftc.gov/news-events/news/press-releases/2014/01/apple-inc-will-provide-full-consumer-refunds-least-325-million-settle-ftc-complaint-it-charged-kids
43. JURIST. FTC settles Amazon Prime deceptive practices suit for $2.5B. Sep 2025. https://www.jurist.org/news/2025/09/ftc-settles-amazon-prime-deceptive-practices-suit-for-2-5b/
44. Greenberg Traurig. Eighth Circuit vacates FTC's Click-to-Cancel rule. Jul 2025. https://www.gtlaw.com/en/insights/2025/7/eighth-circuit-vacates-ftcs-click-to-cancel-rule ; Morgan Lewis: https://www.morganlewis.com/pubs/2025/07/ftcs-click-to-cancel-rule-vacated-ahead-of-planned-july-14-effective-date
45. Regulation (EU) 2022/2065 (Digital Services Act), Article 25. https://www.springlex.eu/en/packages/dsa/dsa-regulation/article-25/
46. Regulation (EU) 2016/679 (GDPR), Article 7(3). https://gdpr-info.eu/art-7-gdpr/
47. UK ICO. Age appropriate design code, standard 13: Nudge techniques. https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/childrens-information/childrens-code-guidance-and-resources/age-appropriate-design-a-code-of-practice-for-online-services/13-nudge-techniques/
48. Apple. App Review Guidelines (sections 1.3, 3.1.2(a), 3.1.2(c), 5.1.1(iv), 5.1.1(v)). https://developer.apple.com/app-store/review/guidelines/
49. Google Play Console Help. Subscriptions policy. https://support.google.com/googleplay/android-developer/answer/9900533
50. Barber BM, Huang X, Odean T, Schwarz C. Attention-induced trading and returns: evidence from Robinhood users. J Finance 2022;77(6):3141-3190. Working-paper copy: https://iimb.ac.in/sites/default/files/inline-files/attention-induced-trading.pdf ; summary: https://www.ucdavis.edu/curiosity/blog/what-effect-brokerage-robinhood-having-stock-market
