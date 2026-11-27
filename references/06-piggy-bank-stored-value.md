# 6. The Piggy Bank — each use should leave behind value the user can see, owns, and would choose to keep

## The video's claims, checked

| Claim | Verdict | What the evidence says |
|---|---|---|
| "Netflix estimates its recommendation system saves it a billion dollars a year." | Partly accurate | The real sentence, from two Netflix executives in 2015, is "We think the combined effect of personalization and recommendations save us more than $1B per year." The money comes from churn being "reduced by several percentage points" over years of work. It is the company's own estimate, gives no method, and dates from 2015, when Netflix had 65 million members [1]. |
| Every use leaves something behind (taste, playlists, friends, progress), so leaving means starting over. | Partly accurate | Built-up assets do create switching costs and network lock-in [26][27], and people value what they made themselves more highly [3][5]. "Starting over" is a design choice, though. GDPR Art. 20 gives users a right to export data they provided [30], and large platforms now move playlists and photos directly between rival services [45]. |
| Test: "If someone uninstalls today, do they lose anything?" | Partly accurate | It is a useful audit prompt, but no study tests it. Uninstalling is different from leaving, because synced and backed-up data survives a reinstall. The better test asks two things: would the user lose something *they* value, and could they take it with them? |
| Learn from what users do, then give them better personalisation. | Partly accurate | Personalisation raises engagement in large field experiments (Netflix [1]; Spotify +28.90% podcast streams [24]). The data collected must still be necessary and lawful: GDPR data minimisation [30], ePrivacy consent for on-device access [31], and Apple ATT for cross-company tracking [33]. Collecting data covertly lowers the response to personalised content [25]. |
| Give users something that builds up (progress, levels) that "they know they would lose". | Partly accurate | Loss aversion holds on average (mean λ ≈ 1.96 across 607 estimates [14]) but varies by person and is disputed [12][13]. Intact streaks and visible progress increase continuation [17][22]. Highlighting a *broken* streak lowers it (45.21% vs 60.90%), and in the streak studies the effect ran through sense of accomplishment, not negative emotion [17]. |
| (Implied, from *Hooked*) Investment "loads the next trigger" and makes the product better with use. | Unverifiable | *Hooked* is a practitioner model built from observing products [2]. I found no controlled test of the full Hook loop, only descriptive case studies [46]. Its parts (IKEA effect, endowment, switching costs) have separate evidence, reviewed below. |

## The science

**Mechanism.** Stored value works through several mechanisms, and they are easy to confuse. (1) *Product improvement*: the product works better for this user because of their history. Personalisation helps people find what they want, and this is where Netflix says most of the money comes from [1]. (2) *Psychological ownership*: effort and ownership raise how much people value what they made or hold (IKEA effect, endowment effect) [3][6]. (3) *Goal progress*: a visible streak or progress bar becomes a goal in itself, and people work to keep it going [17][22]. (4) *Switching costs and network effects*: leaving means rebuilding data, skills and relationships elsewhere, which gives the incumbent market power over existing users [26][27]. Mechanism 1 serves the user. Mechanism 4 can serve the firm *against* the user, and that is where the regulators below step in.

### Key studies

**Investment and labour**
- *Norton, Mochon & Ariely (2012)* [3], four lab experiments.
  - Exp. 1A (N=52): people who assembled an IKEA box bid $0.78 for it, against $0.48 from people who only inspected one (t(50)=2.12, p<.05).
  - Exp. 1B (N=106): novices bid $0.23 for their own origami, close to others' bids for expert origami ($0.27). Others bid only $0.05 for the novices' pieces.
  - Exp. 2 (N=118, Lego): builders bid about twice as much for their own set as for their partner's. The effect disappeared when they had to take their set apart (t(39)=1.20, p=.23).
  - Exp. 3 (N=39): people who finished the box bid $1.46, against $0.59 from those stopped before the last two steps.
  - Robustness: samples are small and several p-values sit near .05. A conceptual replication by Sarstedt, Neubert & Barth (2017) supported the effect and pointed to psychological ownership as a mediator [4]. I could not open its full text for sample sizes. I found no preregistered direct replication and no failed one.
- *Franke, Schreier & Kaiser (2010)* [5]: across five experiments, people would pay more for self-designed products. Feelings of accomplishment mediated the effect, and it depended on the outcome and on how much the person felt they contributed (abstract-level; full text not read).
- *Eyal (Hooked; essay c. 2012)* [2] defines investment as the phase where "the user is prompted to put something of value back into the system" and says "every time users input data, they create stored value". The forms he lists are time, money, physical effort, social capital and personal data. His examples are the Twitter follow and Facebook and Pinterest as "stored value products", and he says Evernote, Salesforce and Pandora got users to "do bits of work."

**Ownership and loss**
- *Kahneman, Knetsch & Thaler (1990)* [6], with mugs selling for $6.00 at the campus bookstore. In the first mug markets, median selling prices were more than twice median buying prices and only 20% of the expected trades happened (V/V* = .20); across the consumption-good markets V/V* averaged .31.
  - Exp. 6: median valuations were $7.12 for sellers, $3.12 for choosers and $2.87 for buyers.
  - Exp. 7 (117 students): $7.00, $3.50 and $2.00.
  - In a mug-or-chocolate swap, 89% of mug owners kept the mug (N=76). Only 10% of chocolate owners swapped for it (N=87), against 56% of people given a free choice (N=55).
- *The endowment-effect debate.*
  - Plott & Zeiler (2005) trained subjects on the elicitation procedure and found no WTA–WTP gap for mugs [7].
  - Isoni, Loomes & Sugden (2011) confirmed that the mug gap was absent but found a persistent gap for lotteries [8].
  - Fehr, Hakimov & Kübler (2015) could not replicate Plott & Zeiler: the mug gap persisted, even among subjects who never made dominated choices, and it also appeared with USB sticks [9].
  - Chapman et al. (2023) studied about 4,000 US adults. They replicated the endowment effect for lotteries but found WTA and WTP "at best, weakly correlated" and little link to loss aversion [10].
  - Status: the gap is real in many settings. *Why* it happens (loss aversion, misunderstanding of the procedure, or risk attitudes) is still disputed.
- *Loss aversion.*
  - Gal & Rucker (2018) reviewed the evidence and concluded that losses are not, on balance, shown to weigh more than gains. Gal attributes much of the evidence to inertia and to rational caution about large losses [12].
  - A commentary by Higgins & Liberman in the same journal agreed that loss aversion is less firmly established than usually assumed, while defending prospect theory's broader principle [11].
  - Mrkva, Johnson, Gächter & Herrmann (2020) studied five samples (N=17,720). People at every knowledge level were loss averse. The mean coefficient ranged from 1.12 in small-stakes risky choices to 3.3–3.7 in other studies. Older people were more loss averse (d=0.16) and more educated people less so (d=−0.17). Millionaires still had a median coefficient of 2 [13].
  - Brown, Imai, Vieider & Camerer (2024) meta-analysed 607 estimates from 150 articles and found a mean λ of 1.955 (95% interval 1.820–2.102) [14].
  - Status: loss aversion is robust on average. Its size varied a lot by task and person in Mrkva et al. [13], though the meta-analysis found few study-design features that predicted the estimates [14].
- *Loss framing in a field trial.* Patel et al. (2016) ran a randomised trial with 281 overweight or obese employees and a goal of 7,000 steps a day [16]. Participants hit the goal on 0.45 of days with loss-framed incentives, 0.35 with gain framing, 0.36 with a lottery, and 0.30 in the control group; only the loss arm differed significantly from control. Steps fell in every incentive arm during follow-up, back to control levels, once the incentives stopped.

**Sunk cost**
- *Roth, Robbert & Straus (2015)* [15] meta-analysed 98 effect sizes published 1976–2013. The sunk-cost effect is larger among young people and students, economics education does not reduce it, and time weakens it in decisions about using something already paid for. It covers *monetary* sunk costs only; studies of time or effort investments were excluded.
- Gal argues that the sunk-cost effect is not loss aversion [12]. Evidence for *effort*-based sunk costs is mixed: Otto (2010) failed in three attempts to replicate one [47], while Bogdanov et al. (2026, *Cognition*) found an effort-based sunk-cost effect in two lab experiments (n=36 and n=89) using arithmetic tasks [47]. That matters here, because most stored value in an app is sunk effort, not sunk money. Treat "users stay because of effort they already put in" as plausible but not shown for apps.

**Progress and streaks**
- *Silverman & Barasch (2023, JCR)* [17], seven studies.
  - Field study: 980 university employees in a 30-day challenge to walk 7,000 steps a day. An intact logged streak predicted meeting the goal the next day; a broken one predicted missing it (intact vs broken b=0.38, SE .03; broken-streak dummy b=−1.01).
  - Lab-app experiments (N≈400–600 each, powered in advance, mostly MTurk):
    - Study 2: 66.23% continued exercising after an intact logged streak, against 57.86% after a broken one.
    - Study 3: showing the log raised continuation after an intact streak (92.47% vs 64.94% without the log) but *lowered* it after a broken one (45.21% vs 60.90%).
    - Study 7: 93.14% continued with an intact streak, 68.66% with a broken one, and 85.20% with a broken streak they could repair.
  - The effect was stronger when people blamed themselves for the break.
  - Sense of accomplishment mediated the effect and negative emotion did not, which points to goal pursuit more than fear of loss.
  - Pilot survey: 59% had "gone out of their way" to keep an app streak.
  - I found no independent replication.
- *Duolingo's own A/B tests* (company blog posts, not peer reviewed; the 2020 post says its figures are relative changes, the 2022 post calls the +0.38% relative and does not say for the +1.7%):
  - Separating the streak from the daily goal raised Day-14 retention 3.3% and the share of daily learners on a streak 10.5% [18].
  - Showing a streak animation raised the chance a new learner was still active 7 days later by 1.7% [19].
  - Letting learners equip two Streak Freezes raised daily active learners by 0.38% [19].
  - Learners offered the Weekend Amulet were 4% more likely to return a week later and 5% less likely to lose their streak [20].
  - Streak Wager raised Day-7 retention 14% [20].
  - "Users at a 7-day streak are 2.4× more likely to return the next day" is correlational [18].
- *Sharif & Shu (2017; 2021)* [21]: people prefer goals with explicit "emergency reserves" (slack with a cost) and persist more with them, partly to avoid using the reserve; reserve framing also raised persistence after a subgoal failure (one field and four lab studies).
- *Nunes & Drèze (2006)* [22], 300 car-wash customers. A 10-stamp card that came with 2 stamps already filled in was completed by 34% of customers, against 19% for a blank 8-stamp card. Both needed 8 purchases. Those percentages come from secondary reports; I could not open the paper.
- *Dai, Milkman & Riis (2014)* [23]: Google searches for "diet", gym visits and goal commitments rise after "fresh start" dates (new week, month, year, semester, birthday, holiday). Three archival field studies; the data are observational, and the gym data come from a single university gym.

**Personalisation**
- *Gomez-Uribe & Hunt (2015)* [1], Netflix:
  - Recommendations influence about 80% of hours streamed, and personalisation makes the effective catalogue about 4× larger.
  - Monthly churn is "low single-digits", and much of it comes from payment failures.
  - Retention is the main A/B metric, with medium-term engagement used as a proxy.
  - New members get a taste survey at sign-up to solve cold start.
  - The paper says revenue tracks member value *because* "we make it very simple to cancel the subscription at any time."
- *Holtz et al. (2020)* [24], a randomised experiment on Spotify. Personalised podcast recommendations raised podcast streams 28.90% but cut each user's podcast diversity 11.51%. Effects faded after the experiment ended.
- *Aguirre et al. (2015)* [25]: in a Facebook field study, click-through on personalised ads fell when people learned their data had been collected without consent. In three experiments, covert collection raised feelings of vulnerability, while overt collection and trust-building cues offset the negative effect.

**Switching costs and networks**
- Klemperer (1995) [26], a survey: with switching costs, current market share drives future profit, and firms trade off low prices to win share against high prices that harvest locked-in customers.
- Farrell & Klemperer (2007) [27]: lock-in gives sellers market power after the purchase. Firms "probably seek incompatibility too often", and the authors favour pro-compatibility policy.

### Boundary conditions
- **Completion.** Effort raises valuation only when the user finishes. Unfinished or destroyed work loses the IKEA effect [3]. An onboarding flow abandoned halfway creates no attachment.
- **After the break.** Once a streak breaks, the same mechanic reduces engagement, more so when people blame themselves [17]. Repair options and slack soften this [17][21].
- **Stakes and person.** Loss aversion is smaller with small stakes and domain experience, and larger in older users [13]. That makes loss-framed nudges strongest on the people least able to shrug them off.
- **Incentives that stop.** Loss-framed effects disappeared when the incentives ended [16], and Spotify's effects faded after its experiment [24]. Expect decay.
- **Covert collection.** Personalisation built on data users did not knowingly give reduces response to it [25].
- **Narrowing.** Optimising for consumption cuts each user's diversity [24]. Over time this can make the product feel stale.
- **Lock-in.** Stored value that keeps users only because leaving is costly (without making the product better) is the switching-cost case [26][27]. Regulators target it ([37][38][42]).

## Finding it in an app (audit)

**In the running product**
- List every asset that builds up for the user: content (notes, photos, playlists, collections), configuration (settings, templates, layouts), history (progress, levels, XP, streaks), reputation (ratings, reviews, badges, followers), relationships (friends, groups), personalisation (does the home screen change with use?), and balances (credits, coins).
- For each asset, record: Is it visible? Does it survive sign-out, a reinstall and a new device? Can the user export it? Can they delete it?
- Streak flow: miss a day on purpose. Record the copy, any notification, whether repair or freeze exists, and what it costs.
- Copy: look for loss threats ("don't lose", "your streak is in danger", "expires", "you'll lose everything") and confirmshaming in the cancel and delete flows.
- Cancel and delete: count the steps to cancel and to delete the account. Check whether export is offered before deletion.
- Onboarding: is taste collected explicitly (as in Netflix's survey) or only inferred from behaviour?
- Consent: ATT prompt, cookie or consent banner, a personalisation on/off control, and an age gate.

**In code (grep these)**

Cross-stack patterns:
- Streaks and progress: `streak|freeze|repair|restore|lastActive|consecutive|xp|level|badge|achievement|progress`
- Loss copy: `lose|lost|expire|forfeit|in danger|reset`
- Export and deletion: `export|download.*data|takeout|backup|deleteAccount|delete_account|account/delete`
- Personalisation: `recommend|personali|forYou|for_you|rank|embedding`
- Tracking calls: `track\(|logEvent|capture\(|autocapture|session_?recording|replay`

Per stack:
- **React Native / Expo**
  - Storage: `AsyncStorage`, `expo-secure-store`, `expo-sqlite`, `react-native-mmkv`, `redux-persist`, zustand `persist`, WatermelonDB, Realm.
  - Tracking: `@react-native-firebase/analytics` (`logEvent`), `posthog-react-native`, `@amplitude/analytics-react-native`, `mixpanel-react-native`, `@segment/analytics-react-native`, `react-native-appsflyer`; ATT via `expo-tracking-transparency` (`requestTrackingPermissionsAsync`).
  - Export: `expo-sharing` (`shareAsync`), `expo-file-system`; reminders: `expo-notifications`.
- **SwiftUI / UIKit**
  - Storage: `@AppStorage`, `UserDefaults`, SwiftData `@Model`/`ModelContainer`, `NSPersistentCloudKitContainer`, `CKContainer`, `NSUbiquitousKeyValueStore`.
  - Tracking: `ATTrackingManager.requestTrackingAuthorization`, `NSUserTrackingUsageDescription`, `ASIdentifierManager`; privacy manifest `PrivacyInfo.xcprivacy` (`NSPrivacyTracking`, `NSPrivacyCollectedDataTypes`).
  - Export: `ShareLink`, `fileExporter`, `UIActivityViewController`, `Transferable`; reminders: `UNCalendarNotificationTrigger`; streak widgets: `WidgetKit`.
- **Android (Kotlin / Compose)**
  - Storage: `preferencesDataStore`, `SharedPreferences`, Room `@Entity`/`@Dao`; backup settings `android:allowBackup`, `android:dataExtractionRules`, `fullBackupContent`.
  - Tracking: `FirebaseAnalytics.getInstance`, `AdvertisingIdClient`, permission `com.google.android.gms.permission.AD_ID`.
  - Export: `ActivityResultContracts.CreateDocument`, `Intent.ACTION_SEND`, `FileProvider`; reminders: `WorkManager` `PeriodicWorkRequest`, `NotificationCompat`.
- **Flutter**
  - Storage: `shared_preferences`, `hive`, `isar`, `sqflite`, `drift`, `cloud_firestore`.
  - Tracking: `firebase_analytics`, `mixpanel_flutter`, `posthog_flutter`, `app_tracking_transparency`.
  - Export: `share_plus` (`shareXFiles`), `path_provider`; reminders: `flutter_local_notifications`.
- **Web**
  - Storage: `localStorage`, `indexedDB.open`, `document.cookie`.
  - Tracking: `gtag(`, `dataLayer.push`, `posthog.capture`, `mixpanel.track`, `amplitude.track`, `analytics.track`, `fbq(`; session replay (`LogRocket`, `FullStory`, `hotjar`, `clarity(`).
  - Consent: `__tcfapi`, `gtag('consent'`, OneTrust, Cookiebot.
  - Export: `URL.createObjectURL` with a `download` attribute; backend: export routes, `DELETE` routes for users, retention jobs (TTL settings).

**Questions the auditor must answer (cite the screen or file for each)**
1. What builds up for the user, and which of those things would the user name as valuable (as opposed to the business)?
2. Is the stored value visible where the user decides whether to come back (home screen, widget, notification)?
3. Does it survive reinstall and a new device? Is it lost silently anywhere?
4. Does the product measurably get *better* with use (personalisation, templates, history), or does it only get harder to leave?
5. What happens the day after a missed streak? Is there slack (freeze, weekly unit, repair)? Does any copy or notification point at the break?
6. Is streak repair or recovery paid? If so, is the price fair relative to a loss the app's own rules caused?
7. Can users export their data in a structured, machine-readable format, and delete their account in the app and on the web?
8. For each tracked event, what is the purpose? Is it necessary? What is the lawful basis or consent? Is there autocapture or session replay that records everything?
9. Does any SDK link data across companies (which needs ATT)? Do the App Privacy label and Play Data safety form match the code?
10. Could minors use the app? If so, is profiling off by default, and do any social streaks create obligations to other people?

## Scoring rubric (0-3)

- **0:** Nothing the user values builds up, or what builds up is lost without warning (local-only data, no sync). Or stored value is used coercively: no in-app account deletion, recovery of value the app's own rules destroyed sold for money with no free path, or a hard-to-cancel subscription.
- **1:** Something builds up but is invisible or of little value to the user (opaque points, internal analytics only). Or it is visible but fragile: one miss resets the streak, nothing syncs, and loss-threat copy or "you broke your streak" notifications appear.
- **2:** The user can see value building up that they would name themselves (content, progress, personalisation that improves results). It syncs across devices and reinstalls. Streaks have at least one form of slack. Account deletion meets Apple and Play rules. Tracking matches the privacy labels, and consent is collected where required.
- **3:** Everything in level 2, plus:
  - Users can export (and ideally import) their data in a usable format.
  - Personalisation is explained and can be turned off.
  - Taste is partly collected explicitly.
  - Streak mechanics forgive misses and never shame.
  - Every tracked event maps to a purpose.
  - Effects are measured with guardrail metrics.
  - For minors, profiling is off by default.
- **Cap rule:** any guardrail violation in the Guardrails section caps the score at 1, whatever the retention benefit.

## Design moves

Ranked by strength of evidence, strongest first.

1. **Personalise from data the user knowingly gives, so the product improves with use.**
   - Why it works: better matching raises take-rate, engagement and retention. This is the mechanism behind Netflix's $1B estimate, not fear of loss [1]. Supported by large field A/B tests [1][24].
   - Example: Netflix's sign-up taste survey feeds every algorithm [1]. Spotify recommends podcasts from music history [24].
   - Cost and risk: data minimisation and consent work [30][31]; cold start; narrower consumption [24]; engineering cost. Detecting a 0.1-point retention change at 50% retention needs about 2 million users per arm [1], so small apps should judge on engagement proxies and larger effects.
2. **Make built-up progress visible, and start people partway.**
   - Why it works: goal progress motivates; artificial head starts raise completion [22]; an intact logged streak raises continuation [17].
   - Example: Duolingo's streak animation, +1.7% 7-day activity among new learners [19].
   - Cost and risk: vanity counters that track nothing the user cares about; progress inflation that users notice.
3. **Build slack into streaks, and never announce the break.**
   - Why it works: repair restored most of the lost continuation (85.20% vs 68.66%) [17]; emergency reserves raise persistence after failure [21]; fresh-start dates help people restart [23]. Silverman & Barasch recommend not sending broken-streak notifications [17].
   - Examples: Duolingo Streak Freeze (+0.38% daily active learners) and Weekend Amulet (+4% return a week later) [19][20]; Snapchat's one free Streak Restore, with more restores available in the app (Snap's post does not say what they cost) [29].
   - Cost and risk: slack makes streaks mean less [17]. Paid recovery of a loss your own rules created can read as ransom. Keep a free path.
4. **Let users make things that are theirs** (collections, playlists, templates, avatars, configured dashboards).
   - Why it works: IKEA effect and "I designed it myself" effect [3][5], with ownership as the proposed mediator [4]. Lab evidence with small samples.
   - Example: Eyal's Pinterest boards and Evernote notes [2]; playlists, valuable enough that Apple and Google built a transfer tool for them [45].
   - Cost and risk: effort is friction, which conflicts with the Lazy Thumb law. Keep each creation small and completable [3].
5. **Grow the relationship graph** (follows, friends, shared spaces, reputation).
   - Why it works: network effects and switching costs [26][27]; Eyal's "follow" as investment [2]. The evidence is theory plus observational studies. I found no app-level causal study.
   - Cost and risk: social obligation pressure. In a cross-sectional survey of 2,483 Belgian adolescents (mean age 13.5), Snapchat streaks were associated with problematic smartphone use; the abstract calls the streak-length correlations weak [28]. Gatekeepers face portability duties [38].
6. **Make the stored value portable** (export, import, direct transfer).
   - Why it works: I found no study measuring its effect on retention; say so if asked. It is required for data provided under consent or contract [30], and it keeps the piggy bank on the user's side.
   - Example: Google Photos to iCloud Photos via the Data Transfer Initiative (2024) [45]. Netflix credits easy cancellation for keeping revenue in line with member value [1].
   - Cost and risk: easier switching for users who were only staying because of switching costs. That is the point.
7. **Loss-framed reminders** ("keep your 30-day streak").
   - Why it works: weakest evidence for this use. Only loss-framed cash incentives beat control (0.45 vs 0.30 of days; gain framing 0.35), and the effect did not last [16]. Loss aversion is contested [12] and varies by person [13]. Use it only while a streak is intact, never after it breaks [17].
   - Cost and risk: anxiety, notification fatigue, and a larger effect on older users [13].

## Guardrails

**Where this law becomes harm**
- Value that keeps users only because leaving is costly, not because staying is better.
- Hostage data: no export, deletion buried, or "you'll lose everything" interstitials in cancel and delete flows.
- Expiry the app invented itself (points that expire, streaks that reset on one miss), especially when recovery is sold.
- "Track every click" with autocapture or session replay and no purpose or consent.
- Social streaks that make a child's friendships depend on daily use.

**Law and regulators**
- **GDPR**
  - Art. 5(1)(b), (c), (e): purpose limitation, data minimisation ("limited to what is necessary") and storage limitation [30].
  - Art. 20: export in a "structured, commonly used and machine-readable format", and direct transfer "where technically feasible", for data processed by automated means on the basis of consent or contract [30].
- **ePrivacy Art. 5(3)**: storing or accessing information on the device needs consent unless strictly necessary. The EDPB's Guidelines 2/2023 (v2, adopted 7 Oct 2024) set out its broad technical scope [31]. Whether a given analytics SDK needs consent is a legal judgement; flag it, don't rule on it.
- **EU DSA**
  - Art. 25 bans platform interfaces that deceive, manipulate or "materially distort or impair" free and informed decisions. Art. 25(3) lets the Commission issue guidelines on specific practices, including making termination harder than subscribing [37].
  - Art. 38 requires very large platforms to offer at least one recommender option not based on profiling [37].
- **EU DMA Art. 6(9)**: gatekeepers must give effective, free, continuous, real-time data portability [38].
- **UK Age Appropriate Design Code** [39]:
  - Standard 8: collect the minimum personal data needed.
  - Standard 12: profiling off by default.
  - Standard 13: no nudges that lead children to give unnecessary data or weaken their privacy protections.
- **US FTC**
  - Its 2022 dark-patterns report lists interfaces that "obscure or subvert privacy choices", including choices users cannot definitively reject and repeated prompts [40].
  - Epic Games paid $245M over dark-pattern billing, plus a separate $275M COPPA penalty [41].
  - Amazon settled the Prime "Iliad" cancellation case for $2.5B in September 2025 ($1B penalty, $1.5B refunds) [42].
  - The federal click-to-cancel rule was vacated on 8 July 2025 on procedural grounds. Section 5, ROSCA and state auto-renewal laws (for example California, New York and Vermont) still apply [43].
- **California SB 976**: on 9 Sept 2025 the Ninth Circuit let its limits on "addictive" personalised feeds for minors (parental consent required) and its default-private settings take effect. Some provisions remain blocked and litigation continues [44].

**Store policies**
- **Apple App Review Guidelines** [32]:
  - 5.1.1(i): a privacy policy covering retention and deletion.
  - 5.1.1(iii): data minimisation.
  - 5.1.1(v): in-app account deletion.
  - 5.1.2(i): ATT permission to track.
  - 5.1.2(iii): no surreptitious user profiles.
  - 1.3 and 5.1.4(a): kids apps "should not include third-party analytics or third-party advertising" (narrow exceptions under 1.3 and 5.1.4(b)).
  - 3.1.2(a): no tricking users into subscriptions.
  - 5.6: no manipulative practices and no forcing users to "share unnecessary data".
  - Privacy labels and SDK privacy manifests must match actual collection [33].
- **Google Play**:
  - The Data safety section covers third-party SDKs [34].
  - The account deletion requirement covers an in-app path plus a web link. Deletion must include the user data associated with the account (limited retention is allowed if disclosed), and the Data safety form must disclose deletion practices and the web link [35].
  - The Families policies bar child-only apps from transmitting the AAID or requesting precise location, and the ad format rules ban "shocking or emotionally manipulative tactics to encourage ads viewing or in-app purchases" [36].

**Minors and vulnerable users.** Turn profiling and social streaks off by default for under-18s. Never sell streak recovery to children. Remember that older users are more loss averse [13], so loss copy weighs harder on them.

**When not to pull this lever.**
- Apps whose success is the user graduating (quitting smoking, therapy courses, debt payoff).
- Health and finance records the user needs elsewhere: export first, always.
- Gambling-adjacent products.
- Any case where the "value" exists only to raise the cost of leaving.

## Measuring it

- **Primary metric:** D30 and D90 retention, or monthly churn for subscriptions, randomised at the user level. Netflix uses retention as the main metric and medium-term engagement as an earlier proxy [1].
- **Guardrail metrics:**
  - Export and deletion request rate, and time to complete each.
  - Notification opt-outs, uninstalls, and the 7-day return rate of users whose streak just broke [17].
  - Paid streak-repair purchase rate and refund requests.
  - Support tickets and reviews mentioning streak loss or anxiety.
  - Consent and ATT opt-in rates.
  - Individual consumption diversity [24].
  - Late-night sessions among minors.
- **Experiment design:**
  - Run an A/B test for each move, and keep a small long-term holdout (no personalisation, or no streak) to measure the cumulative effect.
  - Prefer new users, who have no old version to compare against [1].
  - Run at least 4–8 weeks. Subscription apps should add one full billing cycle, because trials hide churn [1].
  - Keep a follow-up period after any incentive ends, since effects can vanish [16][24].
  - Power the test honestly: a 0.1-point retention change needs about 2 million users per arm [1].
  - Rerun any retention "win" that engagement metrics do not support. Netflix found such wins usually fail to repeat [1].
  - Report Duolingo-style results as relative or absolute explicitly [18].

## Sources

1. Gomez-Uribe, C. A., & Hunt, N. (2015). The Netflix recommender system: Algorithms, business value, and innovation. *ACM Trans. Manage. Inf. Syst.* 6(4), Art. 13. https://doi.org/10.1145/2843948 (PDF read: https://gwern.net/doc/reinforcement-learning/exploration/2015-gomezuribe.pdf)
2. Eyal, N. (c. 2012). User investment: Make your users do the work. https://www.nirandfar.com/makeyourusersdothework/ ; and *Hooked* course lesson "Invest for future benefits: loading the next triggers" (CreativeLive), https://site.creativelive.com/class/hooked-how-to-keep-customers-coming-back-nir-eyal/lessons/invest-for-future-benefits-loading-the-next-triggers (seen in search results only).
3. Norton, M. I., Mochon, D., & Ariely, D. (2012). The IKEA effect: When labor leads to love. *J. Consumer Psychology* 22(3), 453–460. https://doi.org/10.1016/j.jcps.2011.08.002 (full text: https://dash.harvard.edu/handle/1/12136084)
4. Sarstedt, M., Neubert, D., & Barth, K. (2017). The IKEA effect: A conceptual replication. *J. Marketing Behavior* 2(4), 307–312. https://doi.org/10.1561/107.00000039 (abstract only)
5. Franke, N., Schreier, M., & Kaiser, U. (2010). The "I designed it myself" effect in mass customization. *Management Science* 56(1), 125–140. https://doi.org/10.1287/mnsc.1090.1077 (abstract only)
6. Kahneman, D., Knetsch, J. L., & Thaler, R. H. (1990). Experimental tests of the endowment effect and the Coase theorem. *J. Political Economy* 98(6), 1325–1348. https://web.mit.edu/curhan/www/docs/Articles/15341_Readings/Behavioral_Decision_Theory/Kahneman_et_al_1990_Experimental_tests.pdf
7. Plott, C. R., & Zeiler, K. (2005). The willingness to pay–willingness to accept gap, the "endowment effect," subject misconceptions, and experimental procedures for eliciting valuations. *American Economic Review* 95(3), 530–545. https://doi.org/10.1257/0002828054201387
8. Isoni, A., Loomes, G., & Sugden, R. (2011). The WTP–WTA gap, the endowment effect, subject misconceptions…: Comment. *American Economic Review* 101(2), 991–1011. https://econpapers.repec.org/RePEc:aea:aecrev:v:101:y:2011:i:2:p:991-1011
9. Fehr, D., Hakimov, R., & Kübler, D. (2015). The willingness to pay–willingness to accept gap: A failed replication of Plott and Zeiler. *European Economic Review* 78, 120–128. https://econpapers.repec.org/RePEc:eee:eecrev:v:78:y:2015:i:c:p:120-128
10. Chapman, J., Dean, M., Ortoleva, P., Snowberg, E., & Camerer, C. (2023). Willingness to accept, willingness to pay, and loss aversion. NBER WP 30836. https://www.nber.org/papers/w30836
11. Higgins, E. T., & Liberman, N. (2018). The loss of loss aversion: Paying attention to reference points. *J. Consumer Psychology* 28(3), 523–532. https://doi.org/10.1002/jcpy.1045 (abstract only)
12. Gal, D., & Rucker, D. D. (2018). The loss of loss aversion: Will it loom larger than its gain? *J. Consumer Psychology* 28(3), 497–516. https://doi.org/10.1002/jcpy.1047 ; Gal, D. (2018, July 31). Why the most important idea in behavioral decision-making is a fallacy. *Scientific American* blog. https://www.scientificamerican.com/blog/observations/why-the-most-important-idea-in-behavioral-decision-making-is-a-fallacy/
13. Mrkva, K., Johnson, E. J., Gächter, S., & Herrmann, A. (2020). Moderating loss aversion: Loss aversion has moderators, but reports of its death are greatly exaggerated. *J. Consumer Psychology* 30(3), 407–428. https://doi.org/10.1002/jcpy.1156
14. Brown, A. L., Imai, T., Vieider, F. M., & Camerer, C. F. (2024). Meta-analysis of empirical estimates of loss aversion. *J. Economic Literature* 62(2), 485–516. https://doi.org/10.1257/jel.20221698 (abstract only; estimates published 1992–2017)
15. Roth, S., Robbert, T., & Straus, L. (2015; online 2014). On the sunk-cost effect in economic decision-making: A meta-analytic review. *Business Research* 8, 99–138. https://doi.org/10.1007/s40685-014-0014-8 (full text read)
16. Patel, M. S., et al. (2016). Framing financial incentives to increase physical activity among overweight and obese adults: A randomized, controlled trial. *Annals of Internal Medicine* 164(6), 385–394. https://pubmed.ncbi.nlm.nih.gov/26881417/
17. Silverman, J., & Barasch, A. (2023). On or off track: How (broken) streaks affect consumer decisions. *J. Consumer Research* 49(6), 1095–1117. https://doi.org/10.1093/jcr/ucac029 (accepted manuscript read: https://udspace.udel.edu/items/42ce576b-8e1f-429a-8541-e29e48dbcfbb)
18. Yu, A. (2020, Nov 19). Improving the streak: Forming habits one lesson at a time. Duolingo Blog. https://blog.duolingo.com/improving-the-streak
19. Mansur, O. (2022, Jan 31). How Duolingo's streak builds habit. Duolingo Blog. https://blog.duolingo.com/how-duolingo-streak-builds-habit
20. Loh, K. H. (2017, May 10). How streaks keep Duolingo learners committed to their language goals. Duolingo Blog. https://blog.duolingo.com/how-streaks-keep-duolingo-learners-committed-to-their-language-goals
21. Sharif, M. A., & Shu, S. B. (2017). The benefits of emergency reserves: Greater preference and persistence for goals that have slack with a cost. *J. Marketing Research* 54(3), 495–509. https://doi.org/10.1509/jmr.15.0231 ; Sharif & Shu (2021). Nudging persistence after failure through emergency reserves. *OBHDP* 163, 17–29. https://econpapers.repec.org/RePEc:eee:jobhdp:v:163:y:2021:i:c:p:17-29
22. Nunes, J. C., & Drèze, X. (2006). The endowed progress effect. *J. Consumer Research* 32(4), 504–512. https://ideas.repec.org/a/oup/jconrs/v32y2006i4p504-512.html (34% vs 19% from secondary reports; paper not opened)
23. Dai, H., Milkman, K. L., & Riis, J. (2014). The fresh start effect: Temporal landmarks motivate aspirational behavior. *Management Science* 60(10), 2563–2582. https://doi.org/10.1287/mnsc.2014.1901
24. Holtz, D., Carterette, B., Chandar, P., Nazari, Z., Cramer, H., & Aral, S. (2020). The engagement-diversity connection: Evidence from a field experiment on Spotify. arXiv:2003.08203. https://arxiv.org/abs/2003.08203
25. Aguirre, E., Mahr, D., Grewal, D., de Ruyter, K., & Wetzels, M. (2015). Unraveling the personalization paradox. *J. Retailing* 91(1), 34–49. https://doi.org/10.1016/j.jretai.2014.09.005
26. Klemperer, P. (1995). Competition when consumers have switching costs. *Review of Economic Studies* 62(4), 515–539. https://doi.org/10.2307/2298075
27. Farrell, J., & Klemperer, P. (2007). Coordination and lock-in: Competition with switching costs and network effects. *Handbook of Industrial Organization* Vol. 3, Ch. 31, 1967–2072. https://doi.org/10.1016/S1573-448X(06)03031-7
28. van Essen, C. M., & Van Ouytsel, J. (2023). Snapchat streaks—How are these forms of gamified interactions associated with problematic smartphone use and fear of missing out among early adolescents? *Telematics and Informatics Reports* 11, 100087. https://doaj.org/article/7e7e45c958c74b29ba203607b6f4a840 (abstract only)
29. Snap Inc. (2023, Mar 1). Keep the streak with Restore. https://newsroom.snap.com/keep-the-streak-with-restore
30. GDPR, Regulation (EU) 2016/679, Art. 5 and Art. 20. https://gdpr-info.eu/art-5-gdpr/ ; https://gdpr-info.eu/art-20-gdpr/
31. EDPB (2024). Guidelines 2/2023 on Technical Scope of Art. 5(3) of ePrivacy Directive, v2.0 (adopted 7 Oct 2024; the text covers SDKs that send information from the device). https://edpb.europa.eu/system/files/2024-10/edpb_guidelines_202302_technical_scope_art_53_eprivacydirective_v2_en_0.pdf
32. Apple. App Review Guidelines (sections 1.3, 3.1.2, 5.1.1, 5.1.2, 5.1.4, 5.6). https://developer.apple.com/app-store/review/guidelines/
33. Apple. User privacy and data use (ATT, tracking definition, privacy labels, privacy manifests). https://developer.apple.com/app-store/user-privacy-and-data-use/
34. Google Play Console Help. Provide information for Google Play's Data safety section. https://support.google.com/googleplay/android-developer/answer/10787469
35. Google Play Console Help. Understanding Google Play's app account deletion requirements. https://support.google.com/googleplay/android-developer/answer/13327111
36. Google Play. Families policies. https://support.google.com/googleplay/android-developer/answer/9893335
37. Digital Services Act, Regulation (EU) 2022/2065, Art. 25 and Art. 38. https://www.eu-digital-services-act.com/Digital_Services_Act_Article_25.html ; https://www.eu-digital-services-act.com/Digital_Services_Act_Article_38.html
38. European Commission, DMA developer portal: End-user data portability (Art. 6(9)). https://digital-markets-act.ec.europa.eu/developer-portal/end-user-data-portability_en
39. ICO. Age appropriate design: a code of practice for online services (standards 8, 12, 13). https://ico.org.uk/for-organisations/guide-to-data-protection/ico-codes-of-practice/age-appropriate-design-a-code-of-practice-for-online-services/code-standards
40. FTC (2022, Sept). Bringing Dark Patterns to Light (staff report). https://www.ftc.gov/system/files/ftc_gov/pdf/P214800%20Dark%20Patterns%20Report%209.14.2022%20-%20FINAL.pdf
41. FTC (2024, Dec). FTC sends refund payments to consumers impacted by Epic Games' unlawful billing practices. https://www.ftc.gov/news-events/news/press-releases/2024/12/ftc-sends-refund-payments-consumers-impacted-epic-games-unlawful-billing-practices ; PBS NewsHour, Fortnite maker Epic Games to settle FTC case, pay $520 million. https://www.pbs.org/newshour/nation/fortnite-maker-epic-games-to-settle-ftc-case-pay-520-million-in-penalties-and-refunds
42. JURIST (2025, Sept). FTC settles Amazon Prime deceptive practices suit for $2.5B. https://www.jurist.org/news/2025/09/ftc-settles-amazon-prime-deceptive-practices-suit-for-2-5b/
43. Fenwick (2025, July). Eighth Circuit vacates FTC's click-to-cancel rule. https://www.fenwick.com/insights/publications/eighth-circuit-vacates-ftcs-click-to-cancel-rule ; DLA Piper (2025, July 16). https://www.dlapiper.com/insights/publications/2025/07/ftcs-click-to-cancel-rule-voided
44. Hunton Andrews Kurth (2025, Sept). Ninth Circuit upholds addictive social media feed ban and default privacy settings for minors in California's SB 976. https://www.hunton.com/privacy-and-cybersecurity-law-blog/ninth-circuit-upholds-addictive-social-media-feed-ban-and-default-privacy-settings-for-minors-in-californias-protecting-our-kids-from-social-media-addiction-act
45. Data Transfer Initiative (2024, July 10). DTI members Apple and Google introduce new photo and video transfer tool. https://dtinit.org/blog/2024/07/10/DTI-members-new-photo-video-tool ; 9to5Google (2024, Aug 29). YouTube Music and Apple Music playlist transfer. https://9to5google.com/2024/08/29/youtube-music-apple-transfer-tool/
46. Lukyanchikova, E., Askarbekuly, N., Aslam, H., & Mazzara, M. (2023). A case study on applications of the Hook model in software products. *Software* (MDPI) 2(2), 292–309. https://doi.org/10.3390/software2020014 (abstract; descriptive case study of Uber and Instagram, not a causal test)
47. Otto, A. R. (2010). Three attempts to replicate the behavioral sunk-cost effect: A note on Cunha and Caldieraro (2009). *Cognitive Science* 34(8), 1379–1383. https://doi.org/10.1111/j.1551-6709.2010.01136.x (cited via Bogdanov et al.; not read) ; Bogdanov, M., Devine, S., Fu, Z., Wang, E., & Otto, A. R. (2026). Throwing good effort after bad: Evidence for a sunk-cost effect in cognitive effort-based decision-making. *Cognition* 275, 106628. https://doi.org/10.1016/j.cognition.2026.106628 (PDF read: https://otto.lab.mcgill.ca/papers/bogdanov_et_al_2026.pdf)
