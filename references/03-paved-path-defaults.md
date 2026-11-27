# 3. The Paved Path — whatever the app does when the user does nothing is the choice most users end up with, so set it on purpose

Citation keys in square brackets point to the numbered Sources at the end.

## The video's claims, checked

| Claim | Verdict | What the evidence says |
|---|---|---|
| Johnson and Goldstein (2003) found about 23% donors in opt-in countries against about 86% in opt-out countries. | Partly accurate | The direction is right and the numbers are wrong. "Effective consent" was 4.25–27.5% in the four opt-in countries (mean about 15%) and 85.9–99.997% in the seven opt-out countries (mean about 98%) [1][2]. No 23% figure appears in the donation data. Both numbers do appear in the 2004 paper, in other examples: 23% is the share choosing full right-to-sue car insurance when it was not the default, and 86% is Madrian & Shea's 401(k) participation under auto-enrollment [2][7]. 86% also matches Sweden's 85.9%. So the video probably mixed examples, though its actual source is unconfirmed. |
| Those figures show how many people are donors. | Wrong | The figures count registrations, or people who never opted out. They do not count donations. Actual donations rose far less: from 14.1 to 16.4 donors per million, a 16.3% increase [2]; 25–30% after controls [3]; no significant difference in deceased donors across 35 OECD countries [4]; and no change in the donation trend after five countries switched to opt-out [35]. |
| People take the preset option. | Partly accurate | It holds on average: d = 0.68 across 58 datasets, about 27 percentage points on binary choices [6]. Heterogeneity is extreme (I² = 98%), with 10 null and 2 reversed results. Defaults are weaker in environmental decisions [6]. |
| TikTok is already playing when you open it. | Accurate | TikTok's help centre says For You is the first feed shown on open. A design critique notes that the app "always automatically opens" on For You and that full-screen play is the default and only view [32]. I could not open the help-centre page itself (HTTP 503). |
| Duolingo lights up the next lesson. | Accurate | In 2022 the single "path" replaced the skill tree, giving learners "a clear path to follow" [30]. The CEO named the goals as "decreasing confusion and increasing learning outcomes" [31]. Users who lost control over lesson order pushed back [31]. |
| Tinder shows the next person. | Accurate (observed) | The card stack shows the next profile automatically. This can be seen in the product. I opened no source for it. |
| Put the core action first on open, with no menu in front of it. | Partly accurate | Default research [6], Apple HIG ("reasonable default settings so most people can immediately start") [23] and NN/g onboarding work [28][29] support it. No study I found tests "landing screen = core action" against retention directly, so it has to be A/B tested. |
| Give every decision a default that is good for both the user and the business. | Partly accurate | Good defaults help users [26]. But consent decisions (tracking, marketing, cookies, children's privacy) must not be pre-set to "yes" [12][13][16][22][24]. Defaults that served the business against the user have drawn large penalties: Epic $520M [17], Amazon $2.5B [19], Vizio [18]. |
| Removing choices helps (the law's name). | Partly accurate | Across studies, choice overload averages "virtually zero" [9]. It appears only under moderators: complex sets, hard tasks, uncertain preferences, and an effort-minimising goal [10]. The jam study is real, but generalising from it is shaky [8][9]. |

## The science

**Mechanism.** Preferences on unfamiliar or unpleasant questions are often not formed in advance. They are built when the question is asked, so the way it is asked shapes the answer [2]. Defaults move choices through three channels [2][6]:
- **Effort.** Keeping the default costs nothing.
- **Endorsement.** People read the preset as the designer's recommendation.
- **Endowment.** The preset becomes the reference point, and loss aversion makes giving it up feel like a loss.

In the meta-analysis, endorsement and endowment predicted larger effects, and ease alone did not [6]. Choice overload is a separate mechanism. Large assortments raise the cost of deciding and the fear of choosing wrong, which can lead to deferral. They do so only when the choice is hard and the person's preferences are unclear [10].

**Key studies**

- **Johnson & Goldstein 2003, *Science* [1]; full write-up in Johnson & Goldstein 2004, *Transplantation* [2].** The *Science* page returned HTTP 403. All numbers below come from the 2004 paper's text and figures, which report the same studies.
  - *Online experiment, N = 161.* Consent to be a donor was 42% under opt-in, 82% under opt-out and 79% under a neutral forced choice. Opt-out and neutral did not differ significantly; only opt-in was lower.
  - *Effective consent by country.* Denmark 4.25%, Netherlands 27.5%, UK 17.17% and Germany 12% (opt-in). Austria 99.98%, Belgium 98%, France 99.91%, Hungary 99.997%, Poland 99.5%, Portugal 99.64% and Sweden 85.9% (opt-out). That is nearly 60 points between the groups, with no overlap.
  - *Actual donations, 1991–2001 regression.* 14.1 vs 16.4 donors per million, +16.3% (P < 0.02).
  - *Other details.* The Dutch mass mailing (12M letters) did not change consent. Under Virginia's mandated choice, over 24% refused to state a preference.
- **Abadie & Gay 2006 [3].** Panel of 22 countries over 10 years. The raw difference was about 16% higher donation in presumed-consent countries, not significant. After controls it rose to 25–30% higher and was significant, including with Spain excluded. The authors warn against reading presumed consent as "the sometimes-portrayed silver-bullet for organ shortage". Living donation may fall in response, and imposing such a law without public support could backfire.
- **Arshad et al. 2019 [4].** 35 OECD countries. Deceased donors were 20.3 vs 15.4 per million, not significant. Living donors were 4.8 vs 15.7, lower under opt-out. Total transplants did not differ. I saw only the abstract figures, through search results.
- **Steffel, Williams & Tannenbaum 2019 review [5].** Consent, donation and transplant rates are higher under presumed consent, but it is "one factor among many"; it needs infrastructure that makes donation possible. I read the abstract through search summaries only.
- **Dallacker, Appelius, Brandmaier, Morais & Hertwig 2024 [35].** Deceased-donor rates in Argentina, Chile, Sweden, Uruguay and Wales showed no rise in trend after each switched to opt-out. Only 5 of 39 switching countries had usable data, so the sample is small. Seen through the abstract and the Max Planck press release.
- **Madrian & Shea 2001 [7].** One US firm switched its 401(k) to automatic enrollment.
  - Participation was 37% for employees hired before the switch, at 3–15 months tenure, and 86% for employees hired under automatic enrollment.
  - 76% of auto-enrolled participants contributed at the 3% default, against about 10% in earlier cohorts.
  - 80% of their contributions went to the default money-market fund, against under 10% before.
  - The authors' 20-year simulation found that by year 4 the median balance under the old opt-in plan exceeded the auto-enrollment balance, because the default anchored people to a low rate and a low-return fund.
  - The authors attribute this to inertia and to reading the default as advice. Johnson & Goldstein [2] paraphrase the result as "31% to 86%" and note that the 3% default cut the number of people saving more than 3%.
  - Replicated in other firms, per [2].
- **Jachimowicz, Duncan, Weber & Johnson 2019 meta-analysis [6].**
  - Coverage: 58 datasets from 35 articles, n = 73,675.
  - Overall: d = 0.68 (95% CI 0.53–0.83); a three-level model gives 0.63. Binary outcomes average a 27.24 percentage-point shift.
  - Spread: I² = 98.21%. 46 studies were significantly positive, 10 null and 2 significantly negative.
  - Moderators: consumer domain stronger (b = 0.73); environmental domain weaker (b = −0.60 with channels in the model); endorsement and endowment positive; ease not significant.
  - Bias: trim-and-fill raised d to 0.80, so if anything large effects are under-reported.
- **Iyengar & Lepper 2000, jam study [8].** A supermarket tasting booth.
  - 60% of 242 passers-by stopped at the 24-jam display, against 40% of 260 at the 6-jam display.
  - 3% (4) of those who stopped at the 24-jam display bought jam, against 30% (31) at the 6-jam display. χ²(1, N = 249) = 32.34. (The stop and purchase percentages match secondary summaries; the scanned original was not machine-readable, so the counts and χ² were not re-checked.)
  - Replication: the later meta-analysis [9] pooled many experiments, several with null results, and found an average effect near zero. The size of the jam gap has not held up as a general rule.
- **Scheibehenne, Greifeneder & Todd 2010 meta-analysis [9].** 63 conditions from 50 experiments, N = 5,036. The mean effect was "virtually zero" with "considerable variance", and no sufficient conditions were identified. A secondary summary gives D = 0.02. I could not confirm that figure in the paper.
- **Chernev, Böckenholt & Goodman 2015 meta-analysis [10].** 99 observations, N = 7,202. Overload grows with choice-set complexity, decision difficulty, preference uncertainty and an effort-minimising goal. With these moderators in the model, the assortment effect is significant.
- **Sludge, Sunstein 2019 [11].** Sludge is friction (paperwork, waiting, extra steps) that keeps people from what they want. Sunstein proposes routine "sludge audits". Friction is the mirror image of a default: it decides how costly it is to leave the paved path.
- **NN/g usability findings.**
  - *Defaults [26].* Users "tend to stick to the defaults". The top search hit drew 42% of clicks, and 34% even after it was secretly swapped with the second.
  - *Progressive disclosure [27].* Show frequent features first and keep to two levels at most.
  - *Tutorials, n = 70 across 4 apps [28].* Readers succeeded 91% of the time and skippers 94% (p = 0.443). Readers rated tasks harder (SEQ 4.92 vs 5.49, p = 0.047).
  - *Onboarding [29].* "Avoid creating app onboarding whenever possible."

**Boundary conditions**

- **Low stakes, high preference.** The effect shrinks when people hold strong prior preferences or expertise [9]. Environmental defaults are weaker [6].
- **Large heterogeneity.** With I² = 98%, published averages do not predict the effect in your app; you have to test [6].
- **A default is not the outcome.** Registration effects shrank or vanished in actual donations [2][3][4]. In app terms, a default that raises "enabled" does not necessarily raise use or retention.
- **A wrong default lowers outcomes for engaged users.** The 3% default pulled some savers down from higher rates [2][7].
- **Lost autonomy causes backlash.** Removing a valued choice (Duolingo's tree) drew organised complaints [31].
- **Perceived self-interest erodes endorsement.** Defaults work partly because they look like advice [6][7]. Once users see a default as serving the business, that channel disappears. This rests on the mechanism, not on an app-specific study.
- **Choice reduction helps only in hard, uncertain choices** [10]. Elsewhere, more options are neutral or helpful [9].
- **Forcing a choice has a cost.** Over 24% refused to answer under Virginia's mandated choice [2].

## Finding it in an app (audit)

**In the running product**

1. Do a fresh install and a cold start. Then do a returning-user cold start. Record the first screen, and count taps from launch to the core action.
2. List everything shown before the core action on first launch and on later launches: splash, carousel, sign-up wall, permission prompts, paywall, rating prompt, "what's new".
3. Open every settings screen and record each toggle's default. Mark each one as a consent setting, a privacy/visibility setting, a usage setting or a monetisation setting.
4. Paywall: which plan is preselected? Is the free trial set to convert automatically? Is the post-trial price as visible as the trial? How many taps does it take to cancel, compared with subscribing?
5. Change a default, then kill the app, update it and switch accounts. Check whether the choice persists or snaps back.
6. Find every screen with many options (plans, categories, content pickers). Check whether a recommended option is marked and how many items are visible at once.
7. Teen and child path: check the defaults for profile visibility, DMs and chat, location, personalisation and time limits.

**In code, by stack**

- **React Native / Expo**
  - Landing route: `initialRouteName`, `unstable_settings`, `app/index.tsx`, `app/(tabs)/_layout.tsx`, `<Redirect href=`, `router.replace(`.
  - Onboarding gates: `hasOnboarded|isFirstLaunch|onboarding` near `AsyncStorage.getItem` or `MMKV`.
  - Defaults: `useState(true)`, `defaultValue=`, `defaultValues:` (react-hook-form), `initialValues` (Formik), `<Switch value={true}`.
  - Launch-time prompts: `requestPermissionsAsync`, `requestTrackingPermissionsAsync`, `Notifications.requestPermissionsAsync` inside root `_layout` or `App.tsx` `useEffect`.
  - Autoplay: `shouldPlay`, `useVideoPlayer` with `player.play()` / `player.loop = true`.
  - Paywall: `Purchases.getOfferings`, `presentPaywall`, a preselected `package`/`annual`.
  - Analytics: `setAnalyticsCollectionEnabled(true)`.
- **SwiftUI / UIKit**
  - Landing view: `WindowGroup {` root view, `TabView(selection:` with `@State var selection =`, `UITabBarController.selectedIndex`, `scene(_:willConnectTo:)`.
  - Onboarding and defaults: `@AppStorage("hasSeenOnboarding")`, `@AppStorage(... ) var x = true`, `UserDefaults.standard.register(defaults:`, `Toggle(isOn:`.
  - Prompts: `requestAuthorization(options:` (UNUserNotificationCenter), `ATTrackingManager.requestTrackingAuthorization`, `requestWhenInUseAuthorization`, `NS*UsageDescription` in `Info.plist`.
  - Autoplay: `.onAppear { player.play() }`, `AVPlayerLooper`.
  - Store: `SubscriptionStoreView`, `Product.products(for:`. Tips: `TipKit`.
- **Android (Kotlin / Compose)**
  - Landing destination: `NavHost(startDestination =`, `app:startDestination` in nav XML, the `MAIN`/`LAUNCHER` activity in `AndroidManifest.xml`.
  - Defaults: `getBoolean("…", true)`, `booleanPreferencesKey` with `?: true`, `android:defaultValue="true"` in preference XML, `PreferenceManager.setDefaultValues`, `mutableStateOf(true)`, `Checkbox(checked = true`, `Switch(checked =`.
  - Prompts: `POST_NOTIFICATIONS`, `RequestPermission()` in `onCreate`.
  - Autoplay: `playWhenReady = true`, `REPEAT_MODE_ONE`.
  - Billing: `launchBillingFlow`.
  - Analytics: manifest `firebase_analytics_collection_enabled`, `google_analytics_default_allow_ad_personalization_signals`.
- **Flutter**
  - Landing route: `MaterialApp(initialRoute:` / `home:`, `GoRouter(initialLocation:` and `redirect:`, `DefaultTabController(initialIndex:`.
  - Defaults: `prefs.getBool('…') ?? true`, `Switch(value:`, `Checkbox(value: true`.
  - Prompts: `Permission.notification.request()` in `main()`/`initState`, `requestTrackingAuthorization`.
  - Autoplay: `VideoPlayerController` with `play()` in `initState`, `setLooping(true)`.
  - Store: `purchases_flutter`, `in_app_purchase`.
- **Web**
  - Pre-set form controls: `<input type="checkbox" checked`, `defaultChecked`, `selected` on `<option>`.
  - Consent: `gtag('consent', 'default'` set to `'granted'`; CMP config in OneTrust/Cookiebot (look for preselected categories).
  - Autoplay: `<video autoplay muted loop`.
  - Prompts: `Notification.requestPermission()` on page load.
  - Routing: router `redirect(`, `localStorage.getItem('onboarded')`.

**Questions the auditor must answer (with evidence)**

1. How many taps from cold start to the core action, for new and for returning users? (Screen recording plus the route config.)
2. What stands in front of the core action on launch 1, 2 and 10+? (List of prompts and the code that triggers them.)
3. For each default: would most users pick it if forced to choose? Is there data, such as an active-choice test or the rate at which users change it? (Settings inventory plus analytics.)
4. Is any consent setting (tracking, marketing pushes, analytics in the EU or UK, data sharing) defaulted on or pre-ticked? (Code line plus screenshot.)
5. Is declining as easy as accepting, and is cancelling as easy as subscribing? (Tap counts for both paths.)
6. Do user changes to defaults persist across restarts, updates and navigation? (Test log.)
7. Where users face many options under uncertainty, is one marked as recommended, and is the recommendation honest (best for the user, not just the highest margin)?
8. Are advanced options at most two levels deep, and is the tutorial skippable and never repeated? [23][27]
9. If minors can use the app, are visibility, chat, location and personalisation off by default? [16][17]

## Scoring rubric (0-3)

- **0**: The core action is buried behind menus, carousels or a launch-time permission or upsell stack. Defaults are arbitrary (alphabetical, empty, or the product's internal order). Or consent and monetisation defaults favour the business: pre-ticked tracking or marketing, a preselected priciest plan with a hidden renewal, child accounts public by default.
- **1**: The core action is reachable in 2–3 taps, or sits behind a one-time gate on every launch. Some sensible defaults exist, but there is no evidence they match user preferences. Consent defaults are legal but asymmetric: declining takes more steps or worse wording than accepting.
- **2**: The app lands on, or one tap from, the core action for returning users. Most defaults are chosen deliberately and documented. Consent is off by default with symmetric choices. Onboarding is short and skippable. Some evidence exists, such as change rates for defaults.
- **3**: Everything in level 2, plus: defaults are validated against an active-choice or neutral benchmark and revisited using change and regret metrics. User changes always persist. Progressive disclosure is at most two levels. Choice sets are curated only where task difficulty or uncertainty is high. Minors get high-privacy and time-protective defaults. Landing and default changes were shipped through A/B tests with guardrails.

## Design moves

Ranked by strength of evidence.

1. **Set each default to what an informed user would choose.**
   - *Why:* Defaults shift choices by about 27 points on average [6]. Johnson & Goldstein's neutral condition (79%) nearly matched opt-out (82%) [2], so a default that matches forced-choice preference moves effort off the user without overriding their wishes.
   - *How:* Use an active-choice test on a sample to find that preference. Prefill predictable values from context, for example a country field set from the event's location in NN/g's example [26].
   - *Example:* Apple tells developers to "provide reasonable default settings so most people can immediately start" [23].
   - *Risk:* A wrong default sticks. Three-quarters of Madrian & Shea's auto-enrolled participants sat at the 3% default [7]. Review defaults periodically.
2. **Make the core action the landing state.** For returning users, open on the thing they come for: the feed, the next lesson, the next card.
   - *Why:* The status quo is the strongest default. Each screen in front of the core action is sludge [11].
   - *Examples:* TikTok opens on For You [32]. Duolingo's path sets the next lesson [30].
   - *Cost:* Other features lose discoverability, and an abrupt change triggers backlash [31]. For feeds that autoplay, give users a visible off switch, as Netflix does for autoplay previews [34]. See also the Guardrails section and the bottomless-pit law file.
3. **Cut or defer launch-time onboarding, setup and permission prompts.**
   - *Why:* Tutorials showed no benefit in NN/g's test [28], and NN/g says to avoid onboarding where possible [29]. Apple says to postpone nonessential setup, ask for a permission when people first use the feature that needs it (in onboarding only if the app cannot work without it), and not show a skipped tutorial again on later launches [23].
   - *Risk:* A complex app may need contextual tips. Use TipKit or in-context hints rather than carousels.
4. **Use progressive disclosure for settings and advanced features.**
   - *Why:* Novices make fewer errors and experts move faster. Keep it to two levels at most [27].
   - *Risk:* Bury too much and features go unused. Label the "advanced" path clearly.
5. **Curate and recommend only where choices are hard.**
   - *Why:* Overload appears when sets are complex, tasks are hard, preferences are uncertain and users want minimal effort [10]. Otherwise its effect averages near zero [9].
   - *Examples:* Mark one "recommended" plan, or offer a starter pack of content.
   - *Risk:* The recommendation works through endorsement [6]. If it is self-serving (the priciest plan by default), Nielsen warns it costs credibility [26] and regulators may treat it as a dark pattern [18][19].
6. **Persist the user's choices.** Never reset a changed default on restart, update or navigation.
   - *Why:* The Amsterdam court called Meta's feed snapping back to profiled mode a dark pattern [15]. The ICO says to keep the settings a user has applied across updates [16].
   - *Cost:* None. This is a floor, not a lever.
7. **Use active choice for consequential decisions that differ from person to person** (data sharing, public profile, spending limits).
   - *Why:* People hold differing preferences on these, and the law often requires a choice for consent anyway [12][13].
   - *Cost:* Some users will not answer; over 24% refused in Virginia [2]. Provide a safe fallback.

## Guardrails

- **Consent is not a default.** GDPR Recital 32: "silence, pre-ticked boxes or inactivity" are not consent [13]. Article 25(2) requires data protection by default [13]. CJEU *Planet49* (C-673/17, 1 Oct 2019): a pre-ticked cookie box is invalid, whether or not personal data is involved, and the user must be told the cookie's lifetime and whether third parties can access it [12]. In the EU and UK, tracking, ads personalisation, non-essential analytics and marketing must therefore default to off.
- **Apple App Review Guidelines [22].**
  - 5.1.1(ii): consent for data collection, and an easy way to withdraw it.
  - 5.1.1(iv): do not "manipulate, trick, or force" consent.
  - 5.1.2(i): App Tracking Transparency is required, and functionality may not be gated on enabling tracking, location or push.
  - 4.5.4: marketing pushes need explicit opt-in.
  - 3.1.2(a): tricking users into subscriptions leads to removal.
  - 3.1.2(c): describe clearly what the user gets for the price.
  - 5.1.1(v): in-app account deletion is required.
  - 1.3 and 5.1.4: rules for kids.
- **Google Play [24][25].**
  - User Data policy, "Prominent Disclosure & Consent Requirement": consent needs an affirmative action. Navigating away, or an auto-dismissing message, is not consent.
  - Subscriptions policy: disclose the trial length, the price after the trial and how to cancel. A misleading "free trial" layout is a violation.
- **EU Digital Services Act [14][15].**
  - Art. 25 bans interfaces that deceive or manipulate users or impair free choice.
  - Art. 28 requires a high level of privacy, safety and security for minors.
  - Art. 38 requires very large platforms to offer at least one recommender option not based on profiling.
  - The Amsterdam District Court's preliminary ruling against Meta (2 Oct 2025) held that this option must be easy to reach and must not revert, and called the revert a dark pattern. The Court of Appeal upheld it on 10 March 2026, and Meta has filed for cassation [15].
- **UK Age Appropriate Design Code [16].** Standard 7: settings must be "high privacy" by default; personalisation and third-party uses must be switched on by the child; do not nudge children toward lower privacy. Standard 13 bans nudges that push children to share data or turn protections off. Standards 10 (geolocation) and 12 (profiling) require both to be off by default unless there is a compelling reason based on the child's best interests.
- **US.**
  - *Epic.* The FTC's 2022 Epic orders followed on-by-default voice and text chat for children and teens. They total $275M (COPPA) plus $245M (dark patterns), and Epic must now keep chat off by default [17].
  - *Vizio.* Cited in the FTC dark-patterns report for default settings that shared TV viewing data [18].
  - *Amazon.* The 2025 Amazon Prime settlement under ROSCA totals $2.5B. It bans manipulative decline buttons such as "No, I don't want Free Shipping" and requires cancellation through the same channel used to sign up [19].
  - *Click-to-cancel.* The FTC's rule was vacated on 8 July 2025 on procedural grounds. ROSCA, FTC Act §5 and state auto-renewal laws (for example California's) still apply [20].
  - *California.* CCPA regulations (11 CCR §7004) require symmetry in choice; consent obtained through dark patterns is not consent [21].
- **Minors and vulnerable users.** Default to protective values: private profile, restricted contact, location off, and time limits on. TikTok's 60-minute default for under-18s can be overridden with a passcode [33]. I found no evidence on how well it works. Do not apply engagement-maximising defaults (autoplay, unlimited feeds, notifications on) to child accounts.
- **When not to pull the lever:**
  - when the default mainly benefits the business, so you would not defend it as a recommendation;
  - when users hold differing preferences and the stakes are high (money, data, safety);
  - when the default is irreversible, or costly to undo.

## Measuring it

- **Primary metric.** The share of new users who complete the core action in their first session, and the median time from launch to it. Then D1, D7 and D30 retention for that cohort.
- **Default-quality metrics.** For each default, track the change rate (a high rate means a bad default) and the reversal rate after users change it. In an active-choice arm, compare the default's acceptance with the share who choose it freely; the gap measures how much the default overrides preference.
- **Guardrail metrics.**
  - Uninstalls within 7 days.
  - Refund and chargeback requests; cancellations in the first billing period.
  - Rates of notification disabling and tracking denial.
  - Support tickets and complaints that mention "didn't know" or "charged".
  - Night-time and session-length distribution for minors.
  - App-store review sentiment about control or confusion.
- **Experiment design.**
  - *Units.* Randomise at user level, on new installs only, because existing users have already made their choices.
  - *Arms.* Current defaults; proposed defaults; and, for consequential settings, an active-choice arm as the neutral benchmark [2].
  - *Duration.* Run at least 2–4 weeks, and read D30 and the first renewal before calling a winner, since a default can lift sign-ups and later lift churn.
  - *Holdout.* Keep a 5–10% long-term holdout on old defaults.
  - *Novelty and change aversion.* Changing the landing screen for returning users causes an initial dip or spike, as Duolingo's path backlash showed [31]. Analyse returning-user cohorts separately and wait for the curves to stabilise.
  - *Size the test yourself.* Heterogeneity is extreme (I² = 98% [6]), so do not use the d = 0.68 average for sample size or as a prior.

## Sources

1. Johnson, E. J., & Goldstein, D. (2003). Do defaults save lives? *Science*, 302(5649), 1338–1339. https://doi.org/10.1126/science.1091721. Not opened (HTTP 403); its numbers were read from [2].
2. Johnson, E. J., & Goldstein, D. G. (2004). Defaults and donation decisions. *Transplantation*, 78(12), 1713–1716. https://doi.org/10.1097/01.TP.0000149788.10382.B2. PDF: https://www.dangoldstein.com/papers/JohnsonGoldstein_Defaults_Transplantation2004.pdf
3. Abadie, A., & Gay, S. (2006). The impact of presumed consent legislation on cadaveric organ donation: A cross-country study. *Journal of Health Economics*, 25(4), 599–620. https://doi.org/10.1016/j.jhealeco.2006.01.003. Working paper: https://www.nber.org/papers/w10604
4. Arshad, A., Anderson, B., & Sharif, A. (2019). Comparison of organ donation and transplantation rates between opt-out and opt-in systems. *Kidney International*, 95(6), 1453–1460. https://pubmed.ncbi.nlm.nih.gov/31010718/. Abstract figures only, seen through search results.
5. Steffel, M., Williams, E. F., & Tannenbaum, D. (2019). Does changing defaults save lives? Effects of presumed consent organ donation policies. *Behavioral Science & Policy*, 5(1). https://doi.org/10.1177/237946151900500106. Seen through search summaries; DOI and page range not confirmed.
6. Jachimowicz, J. M., Duncan, S., Weber, E. U., & Johnson, E. J. (2019). When and why defaults influence decisions: A meta-analysis of default effects. *Behavioural Public Policy*, 3(2), 159–186. https://doi.org/10.1017/bpp.2018.43
7. Madrian, B. C., & Shea, D. F. (2001). The power of suggestion: Inertia in 401(k) participation and savings behavior. *Quarterly Journal of Economics*, 116(4), 1149–1187. Working paper (NBER w7682, May 2000), from which the figures above were checked: https://www.nber.org/papers/w7682
8. Iyengar, S. S., & Lepper, M. R. (2000). When choice is demotivating: Can one desire too much of a good thing? *Journal of Personality and Social Psychology*, 79(6), 995–1006. https://doi.org/10.1037/0022-3514.79.6.995
9. Scheibehenne, B., Greifeneder, R., & Todd, P. M. (2010). Can there ever be too many options? A meta-analytic review of choice overload. *Journal of Consumer Research*, 37(3), 409–425. https://doi.org/10.1086/651235. Abstract: https://edoc.unibas.ch/48789
10. Chernev, A., Böckenholt, U., & Goodman, J. (2015). Choice overload: A conceptual review and meta-analysis. *Journal of Consumer Psychology*, 25(2), 333–358. https://doi.org/10.1016/j.jcps.2014.08.002
11. Sunstein, C. R. (2019). Sludge and ordeals. *Duke Law Journal*, 68, 1843–1883. https://scholarship.law.duke.edu/dlj/vol68/iss8/6
12. Court of Justice of the EU (2019). Case C-673/17, *Planet49*, judgment of 1 October 2019; Press Release No 125/19. https://curia.europa.eu/jcms/upload/docs/application/pdf/2019-10/cp190125en.pdf
13. Regulation (EU) 2016/679 (GDPR), Recital 32 and Article 25(2). https://gdpr-info.eu/recitals/no-32/ and https://gdpr-info.eu/art-25-gdpr/
14. Regulation (EU) 2022/2065 (Digital Services Act), Arts. 25, 28, 38. https://eur-lex.europa.eu/eli/reg/2022/2065/oj/eng. The EUR-Lex page did not load; article content was taken from legal commentary and the wording of Art. 38 from a quoted fragment.
15. DLA Piper (7 Oct 2025). The Amsterdam court putting the DSA into practice (Bits of Freedom v Meta, ECLI:NL:RBAMS:2025:7253, 2 Oct 2025, preliminary). https://www.dlapiper.com/en/insights/blogs/mse-today/2025/the-amsterdam-court-putting-the-dsa-into-practice. Appeal (Amsterdam Court of Appeal, 10 March 2026, upheld; sanction raised) and cassation filing: DSA Observatory (30 Jul 2026), https://dsa-observatory.eu/2026/07/30/ineffective-by-design-bits-of-freedom-vs-meta-at-the-forefront-of-enforcing-user-control-for-recommender-systems-under-the-dsa/
16. UK Information Commissioner's Office. Age appropriate design code: Standard 7, Default settings; Standard 10, Geolocation; Standard 12, Profiling; Standard 13, Nudge techniques (10 and 12 seen through quoted code text in search results). https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/childrens-information/childrens-code-guidance-and-resources/age-appropriate-design-a-code-of-practice-for-online-services/7-default-settings/
17. US FTC (19 Dec 2022). Fortnite video game maker Epic Games to pay more than half a billion dollars over FTC allegations. https://www.ftc.gov/news-events/news/press-releases/2022/12/fortnite-video-game-maker-epic-games-pay-more-half-billion-dollars-over-ftc-allegations
18. US FTC (15 Sep 2022). FTC report shows rise in sophisticated dark patterns designed to trick and trap consumers (staff report "Bringing Dark Patterns to Light"). https://www.ftc.gov/node/79647
19. US FTC (25 Sep 2025). FTC secures historic $2.5 billion settlement against Amazon. https://www.ftc.gov/news-events/news/press-releases/2025/09/ftc-secures-historic-25-billion-settlement-against-amazon
20. Fenwick (July 2025). Eighth Circuit vacates FTC's click-to-cancel rule. https://www.fenwick.com/insights/publications/eighth-circuit-vacates-ftcs-click-to-cancel-rule. Also Greenberg Traurig: https://www.gtlaw.com/en/insights/2025/7/eighth-circuit-vacates-ftcs-click-to-cancel-rule. Both seen through search results.
21. California Privacy Protection Agency (4 Sep 2024). Enforcement Advisory 2024-02, Avoiding dark patterns: clear and understandable language, symmetry in choice; 11 CCR §7004. https://www.cppa.ca.gov/pdf/enfadvisory202402.pdf. Seen through search results.
22. Apple. App Review Guidelines (sections 1.3, 3.1.2, 4.5.4, 5.1.1, 5.1.2, 5.1.4). https://developer.apple.com/app-store/review/guidelines/
23. Apple. Human Interface Guidelines: Onboarding (updated 10 June 2024). https://developer.apple.com/design/human-interface-guidelines/onboarding
24. Google Play Console Help. User Data policy, "Prominent Disclosure & Consent Requirement". https://support.google.com/googleplay/android-developer/answer/10144311
25. Google Play Console Help. Subscriptions policy. https://support.google.com/googleplay/android-developer/answer/9900533. Seen through search results.
26. Nielsen, J. (25 Sep 2005). The power of defaults. Nielsen Norman Group. https://www.nngroup.com/articles/the-power-of-defaults/
27. Nielsen, J. (3 Dec 2006). Progressive disclosure. Nielsen Norman Group. https://www.nngroup.com/articles/progressive-disclosure/
28. Kendrick, A. (8 Mar 2020). Mobile tutorials: Wasted effort or efficient onboarding? Nielsen Norman Group. https://www.nngroup.com/articles/mobile-tutorials/
29. Kendrick, A. (21 Jun 2020). Mobile-app onboarding: An analysis of components and techniques. Nielsen Norman Group. https://www.nngroup.com/articles/mobile-app-onboarding/
30. Duolingo Blog (6 May 2022). The new Duolingo home screen design. https://blog.duolingo.com/new-duolingo-home-screen-design/
31. Goggin, B. (25 Aug 2022). Duolingo's update redesign: interview with Luis von Ahn. NBC News. https://www.nbcnews.com/tech/tech-news/duolingos-update-redesign-luis-von-ahn-interview-rcna44655
32. Kay, J. (9 Feb 2021). Design critique: TikTok (iOS app). IXD@Pratt. https://ixd.prattsi.org/2021/02/design-critique-tiktok-ios-app/. TikTok Help Center, For You: https://support.tiktok.com/en/getting-started/for-you. The Help Center page returned HTTP 503; its wording was seen through search results.
33. NPR (1 Mar 2023). TikTok sets a new default screen-time limit for teen users. https://www.npr.org/2023/03/01/1160317717/tiktok-teens-screen-time-limit-mental-health
34. Netflix Help Center. How to turn preview autoplay on or off. https://help.netflix.com/en/node/2102
35. Dallacker, M., Appelius, L., Brandmaier, A. M., Morais, A. S., & Hertwig, R. (2024). Opt-out defaults do not increase organ donation rates. *Public Health*. Press release: https://www.mpg.de/23726833/organ-donation-opt-out-defaults-do-not-increase-donation-rates. Full text not opened (HTTP 403); volume and pages not confirmed.
