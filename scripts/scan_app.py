#!/usr/bin/env python3
"""
Map an app's codebase onto the six retention laws before auditing it.

It does not judge anything. It finds where each law lives in the code (notification
calls, empty states, rewards, defaults, stored data, analytics), lists the product
docs and the user-facing copy worth reading, and prints a Markdown map the auditor
then reads file by file.

Usage:
    python scan_app.py <repo_root> [--out map.md] [--json map.json] [--max-files 12]

Standard library only. Works on React Native / Expo, SwiftUI / UIKit, Android
(Kotlin, Java, Compose), Flutter, and web (React, Vue, Svelte, Next) projects,
plus server code that sends pushes or emails.
"""
from __future__ import annotations

import argparse
import bisect
import json
import os
import re
import sys
from collections import defaultdict
from pathlib import Path

SKIP_DIRS = {
    ".git", "node_modules", "Pods", "build", "dist", ".expo", ".next", ".nuxt", ".svelte-kit",
    ".gradle", ".idea", ".vscode", "DerivedData", "vendor", "coverage", ".turbo", ".cache",
    "out", "target", ".dart_tool", "ios/build", "android/build", "__pycache__", ".venv", "venv",
    "web-build", ".output", "storybook-static", ".i18n-work",
}
CODE_EXT = {
    ".ts", ".tsx", ".js", ".jsx", ".mjs", ".cjs", ".swift", ".kt", ".kts", ".java", ".dart",
    ".vue", ".svelte", ".py", ".rb", ".go", ".sql", ".xml", ".plist", ".json", ".strings",
    ".arb", ".yaml", ".yml",
}
DOC_EXT = {".md", ".mdx", ".txt"}
MAX_BYTES = 800_000


def rx(*parts: str, flags: int = re.IGNORECASE) -> re.Pattern:
    return re.compile("|".join(parts), flags)


# Each law: name -> list of (label, pattern). Labels say what a hit means.
LAWS: dict[str, list[tuple[str, re.Pattern]]] = {
    "1 Itch (triggers: push, local reminders, badges, widgets, email)": [
        ("push / local notification API", rx(
            r"scheduleNotificationAsync", r"expo-notifications", r"getExpoPushTokenAsync",
            r"@react-native-firebase/messaging", r"notifee", r"onesignal",
            r"UNUserNotificationCenter", r"UNMutableNotificationContent", r"UNNotificationRequest",
            r"NotificationCompat", r"NotificationChannel", r"FirebaseMessagingService",
            r"flutter_local_notifications", r"FirebaseMessaging", r"PushManager",
            r"showNotification\(", r"Notification\.requestPermission",
        )),
        ("permission prompt / authorization", rx(
            r"requestPermissionsAsync", r"requestAuthorization\(", r"\.provisional",
            r"POST_NOTIFICATIONS", r"requestPermission\(", r"getPermissionsAsync",
        )),
        ("server-side send", rx(
            r"exp\.host/--/api/v2/push", r"expo-server-sdk", r"sendEachForMulticast",
            r"messaging\(\)\.send", r"\bapns\b", r"api\.push\.apple\.com", r"fcm\.googleapis",
            r"web-push", r"sendgrid", r"resend\.emails", r"postmark",
        )),
        ("interruption level / channel importance / quiet time", rx(
            r"interruptionLevel", r"timeSensitive", r"IMPORTANCE_(HIGH|DEFAULT|LOW|MIN)",
            r"quiet[_ -]?(hours|nights?|time|mode)", r"do[_ -]?not[_ -]?disturb", r"silent[_ -]?push",
        )),
        ("badge", rx(r"setBadgeCount", r"applicationIconBadgeNumber", r"setNumber\(", r"badgeCount")),
        ("widget / live activity / glance", rx(
            r"WidgetKit", r"TimelineProvider", r"expo-widgets", r"AppWidgetProvider", r"GlanceAppWidget",
            r"ActivityKit", r"LiveActivity", r"home_widget",
        )),
        ("scheduling / background", rx(
            r"WorkManager", r"AlarmManager", r"BGTaskScheduler", r"expo-background-task",
            r"expo-background-fetch", r"\bcron\b", r"pg_cron", r"schedule\(",
        )),
    ],
    "2 Lazy Thumb (ability: core action, steps, reach)": [
        ("one-tap entry points (quick actions, intents, shortcuts)", rx(
            r"UIApplicationShortcutItem", r"expo-quick-actions", r"AppShortcutsProvider", r"AppIntent",
            r"ShortcutManager", r"shortcuts\.xml", r"Button\(intent:",
        )),
        ("bottom-anchored primary action / FAB", rx(
            r"FloatingActionButton", r"\bFAB\b", r"BottomAppBar", r"safeAreaInset\(edge: \.bottom",
            r"bottomBar", r"ToolbarItem\(placement: \.bottomBar", r"primary(Action|Button|Cta)", r"\bcta\b",
        )),
        ("capture / input shortcuts", rx(
            r"launchCameraAsync", r"expo-camera", r"CameraView", r"AVCaptureSession", r"CameraX",
            r"ImagePicker", r"speech", r"Voice\.", r"SFSpeechRecognizer",
        )),
        ("text entry (each one is a step)", rx(r"<TextInput\b", r"\bTextField\(", r"EditText", r"<input\b", r"<textarea\b")),
        ("touch target sizing", rx(r"hitSlop", r"minHeight:\s*4[48]", r"minimumInteractiveComponentSize", r"\.frame\(minWidth: 44")),
    ],
    "3 Paved Path (defaults, first screen, choices)": [
        ("first route / initial screen", rx(
            r"initialRouteName", r"unstable_settings", r"startDestination", r"@main\b", r"WindowGroup",
            r"rootViewController", r"initialRoute", r"home:\s",
        )),
        ("onboarding / paywall / welcome", rx(r"onboarding", r"welcome", r"paywall", r"getStarted", r"get-started")),
        ("stored defaults", rx(
            r"\bDEFAULT_[A-Z_]+", r"register\(defaults", r"UserDefaults", r"SharedPreferences",
            r"defaultValue", r"initialValue", r"defaultChecked", r"\bdefaults\s*[:=]",
        )),
        ("preselected toggles / options", rx(r"value=\{true\}", r"isOn:\s*true", r"checked=\{true\}", r"selected=\{true\}", r"checked\s*=\s*true")),
        ("autoplay / auto-advance", rx(r"auto[_-]?play", r"shouldPlay", r"autoAdvance", r"playNext")),
    ],
    "4 Slot Machine (rewards, variability, celebration)": [
        ("streaks", rx(r"streak")),
        ("points / levels / badges / achievements", rx(
            r"achievement", r"\bbadge(s)?\b", r"\bxp\b", r"\blevel[_ ]?up", r"\bpoints\b", r"\bcoins?\b",
            r"\bgems?\b", r"leaderboard", r"trophy",
        )),
        ("variability / surprise", rx(r"Math\.random", r"\brandom\(", r"shuffle", r"surprise", r"mystery", r"\bspin\b", r"scratch", r"gacha", r"loot")),
        ("celebration feedback", rx(r"confetti", r"celebrat", r"Haptics\.", r"UIImpactFeedbackGenerator", r"HapticFeedback", r"lottie", r"\brive\b")),
        ("social reward (reactions, likes, replies)", rx(r"reaction", r"likes?_?count", r"onLike", r"\breply_?to\b", r"seen_?at\b", r"read[_ ]?receipt", r"\bnudge")),
    ],
    "5 Bottomless Pit (dead ends, stopping cues, what comes next)": [
        ("empty states", rx(
            r"ListEmptyComponent", r"EmptyState", r"empty[_-]?state", r"ContentUnavailableView",
            r"No results", r"Nothing (here|yet)", r"all caught up", r"isEmpty",
        )),
        ("feeds / pagination / end of list", rx(
            r"onEndReached", r"FlashList", r"FlatList", r"LazyColumn", r"LazyVStack", r"loadMore",
            r"paginat", r"infinite", r"hasNextPage", r"ListFooterComponent",
        )),
        ("error / offline states", rx(r"ErrorBoundary", r"error[_-]?state", r"offline", r"retry", r"Something went wrong")),
        ("completion screens (what happens after the core action)", rx(
            r"(success|complete|completion|finish|done|result|recap|summary)_?(screen|sheet|modal|view|page|card|state)",
            r"onComplete\b", r"onFinish\b", r"\brecap\b", r"what'?s next", r"up next", r"play again",
        )),
        ("exits", rx(r"router\.back", r"navigation\.goBack", r"dismiss\(", r"popBackStack", r"Navigator\.pop")),
    ],
    "6 Piggy Bank (stored value, personalisation, what is lost on uninstall)": [
        ("persistent user data", rx(
            r"AsyncStorage", r"\bMMKV\b", r"expo-sqlite", r"SQLite", r"CoreData", r"SwiftData", r"\bRoom\b",
            r"Hive\.", r"IndexedDB", r"localStorage", r"supabase", r"firestore", r"firebase/database", r"prisma",
        )),
        ("history / collections / progress", rx(r"history", r"timeline", r"collection", r"favou?rites?", r"\bsaved\b", r"progress", r"memories", r"journal", r"archive")),
        ("personalisation / recommendations", rx(r"recommend", r"personali[sz]", r"preferences", r"for[_ ]?you", r"\bfeed\b", r"ranking")),
        ("social graph / partner / invites", rx(r"invite", r"friend", r"follow", r"partner", r"\bpair\b", r"referr")),
        ("export / backup / account deletion (fair exit)", rx(
            r"export_?(my_?|your_?|all_?)?data", r"data_?export", r"\bbackup", r"delete[_ ]?account", r"deleteUser",
            r"download (my|your) data", r"account[_ ]?deletion",
        )),
    ],
    "Measurement (analytics, experiments, tracking consent)": [
        ("analytics SDK / event calls", rx(
            r"posthog", r"amplitude", r"mixpanel", r"segment", r"firebase/analytics", r"@react-native-firebase/analytics",
            r"logEvent\(", r"\.track\(", r"capture\(", r"appsflyer", r"\badjust\b", r"plausible", r"gtag\(",
        )),
        ("experiments / flags", rx(r"statsig", r"growthbook", r"launchdarkly", r"optimizely", r"feature[_ ]?flag", r"\bexperiment", r"ab[_ -]?test", r"remote[_ ]?config", r"app_flags")),
        ("crash / performance", rx(r"sentry", r"crashlytics", r"bugsnag", r"datadog")),
        ("tracking consent", rx(r"ATTrackingManager", r"requestTrackingPermissions", r"NSUserTrackingUsageDescription", r"consent", r"cookie")),
    ],
    "Guardrails (minors, privacy, opt-outs)": [
        ("age / minors", rx(r"\bage[_ ]?gate\b", r"\bminor(s)?\b", r"\bCOPPA\b", r"parental", r"date[_ ]?of[_ ]?birth", r"\bkids\b")),
        ("privacy manifest / policy", rx(r"PrivacyInfo\.xcprivacy", r"privacy[_ -]?policy", r"NSPrivacy", r"data[_ ]?safety")),
        ("user controls over nudges", rx(
            r"unsubscribe", r"opt[_ -]?out", r"notification[_ -]?(settings|prefs|preferences)", r"snooze",
            r"mute[_ ]?(notifications|alerts|partner|thread|chat)", r"reminder[_ ]?(time|pref)",
        )),
    ],
}

DOC_NAME = re.compile(
    r"(readme|claude|agents|constitution|principle|values|guideline|spec|prd|product|onboard|notif|retention|growth|roadmap|plan|strategy|brand|voice|privacy)",
    re.IGNORECASE,
)
COPY_FILE = re.compile(
    r"((^|/)(locales?|i18n|translations?|l10n|lang|langs|messages|copy)(/|\.|$)|strings\.xml$|\.strings$|\.arb$|(^|/)en([-_][A-Z]{2})?\.(json|ts|js|ya?ml)$)",
    re.IGNORECASE,
)
# A line of copy holds a quoted phrase with a space in it (a sentence, not an identifier).
PHRASE = re.compile(r"[\"'>`][^\"'<`]{2,}\s[^\"'<`]{2,}[\"'<`]")
COPY_KEY = re.compile(r"(notif|push|remind|nudge|streak|empty|nothing|caught up|welcome|onboard|come back|miss you|done|great job|congrat)", re.IGNORECASE)


def detect_stack(root: Path) -> list[str]:
    stack = []
    pkg = root / "package.json"
    if pkg.exists():
        try:
            data = json.loads(pkg.read_text(encoding="utf-8", errors="ignore"))
            deps = {**data.get("dependencies", {}), **data.get("devDependencies", {})}
            for name, label in [("expo", "Expo"), ("react-native", "React Native"), ("expo-router", "expo-router"),
                                ("next", "Next.js"), ("react", "React"), ("vue", "Vue"), ("svelte", "Svelte"),
                                ("@supabase/supabase-js", "Supabase"), ("firebase", "Firebase")]:
                if name in deps:
                    stack.append(f"{label} {deps[name]}")
        except Exception:
            stack.append("package.json (unreadable)")
    if (root / "pubspec.yaml").exists():
        stack.append("Flutter")
    if any(root.glob("*.xcodeproj")) or (root / "Package.swift").exists() or any(root.glob("ios/*.xcodeproj")):
        stack.append("iOS native project")
    if any(root.glob("**/build.gradle*")):
        stack.append("Android Gradle project")
    return stack


LANG_CODES = set("""
af am ar az be bg bn bs ca cs cy da de el es et eu fa fi fil fr ga gl gu he hi hr hu hy id is it ja ka kk km kn ko
ky lo lt lv mk ml mn mr ms my nb ne nl no pa pl pt ro ru si sk sl sq sr sv sw ta te th tl tr uk ur uz vi zh zu
""".split())
LOCALE_SEG = re.compile(r"^([a-z]{2,3})(?:[-_][A-Za-z]{2,4})?$")


def foreign_locale(rel: str) -> bool:
    """A translation file in a language other than English: its copy repeats the English one."""
    if not COPY_FILE.search(rel) and ".lproj" not in rel and "values-" not in rel:
        return False
    parts = rel.split("/")
    stems = parts[:-1] + [parts[-1].split(".")[0]]
    for seg in stems:
        seg = seg.replace(".lproj", "")
        if seg.startswith("values-"):
            seg = seg[len("values-"):]
        m = LOCALE_SEG.match(seg)
        if m and m.group(1) in LANG_CODES:
            return True
    return False


def walk(root: Path):
    for dirpath, dirnames, filenames in os.walk(root):
        rel = Path(dirpath).relative_to(root).as_posix()
        if "SKILL.md" in filenames and rel != ".":
            # An agent-skill bundle checked into the repo: instructions for tools, not the app.
            dirnames[:] = []
            continue
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS and f"{rel}/{d}".lstrip("./") not in SKIP_DIRS and not d.startswith(".")]
        for f in filenames:
            yield Path(dirpath) / f


def is_minified(text: str) -> bool:
    lines = text.splitlines()[:20]
    return bool(lines) and sum(len(l) for l in lines) / len(lines) > 400


def routes(root: Path) -> list[str]:
    found = []
    for base in ("app", "src/app", "pages", "src/pages", "screens", "src/screens", "lib/screens", "lib/pages"):
        d = root / base
        if d.is_dir():
            for p in sorted(d.rglob("*")):
                if p.suffix in {".tsx", ".jsx", ".ts", ".js", ".vue", ".svelte", ".dart", ".swift", ".kt"} and not any(s in p.parts for s in SKIP_DIRS):
                    found.append(p.relative_to(root).as_posix())
    return found


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("root")
    ap.add_argument("--out", help="write Markdown here instead of stdout")
    ap.add_argument("--json", help="also write raw hits as JSON")
    ap.add_argument("--max-files", type=int, default=12, help="files listed per signal (default 12)")
    ap.add_argument("--lines", type=int, default=2, help="example lines per file (default 2)")
    args = ap.parse_args()

    root = Path(args.root).resolve()
    if not root.is_dir():
        print(f"not a directory: {root}", file=sys.stderr)
        return 2

    hits: dict[str, dict[str, dict[str, list[tuple[int, str]]]]] = defaultdict(lambda: defaultdict(lambda: defaultdict(list)))
    docs: list[str] = []
    copy: list[tuple[str, int, str]] = []
    scanned = 0

    for path in walk(root):
        rel = path.relative_to(root).as_posix()
        ext = path.suffix.lower()
        try:
            size = path.stat().st_size
        except OSError:
            continue
        if ext in DOC_EXT and DOC_NAME.search(path.name) and size < MAX_BYTES:
            docs.append(rel)
            continue
        if ext not in CODE_EXT or size > MAX_BYTES or path.name in {"package-lock.json", "yarn.lock", "pnpm-lock.yaml"}:
            continue
        if foreign_locale(rel):
            continue
        try:
            text = path.read_text(encoding="utf-8", errors="ignore")
        except OSError:
            continue
        if is_minified(text):
            continue
        scanned += 1
        starts = [0]
        for m in re.finditer(r"\n", text):
            starts.append(m.end())
        lines = text.split("\n")

        def line_of(pos: int) -> int:
            return bisect.bisect_right(starts, pos)

        for law, signals in LAWS.items():
            for label, pat in signals:
                seen: set[int] = set()
                for m in pat.finditer(text):
                    n = line_of(m.start())
                    if n in seen:
                        continue
                    seen.add(n)
                    hits[law][label][rel].append((n, lines[n - 1].strip()[:160]))
                    if len(seen) >= 60:
                        break
        is_copy = bool(COPY_FILE.search(rel)) and ext in {".json", ".ts", ".js", ".strings", ".xml", ".arb", ".yaml", ".yml"}
        if is_copy and len(copy) < 400:
            for m in COPY_KEY.finditer(text):
                n = line_of(m.start())
                if not PHRASE.search(lines[n - 1]):
                    continue
                row = (rel, n, lines[n - 1].strip()[:200])
                if not copy or copy[-1][:2] != row[:2]:
                    copy.append(row)
                if len(copy) >= 400:
                    break

    def count(n: int, word: str) -> str:
        return f"{n} {word}" if n == 1 else f"{n} {word}s"

    out: list[str] = []
    out.append(f"# Retention map: {root.name}\n")
    out.append(f"Scanned {count(scanned, 'code file')}. Stack: {', '.join(detect_stack(root)) or 'unknown'}.\n")
    out.append("Hits are leads to read, not findings. A missing signal can also mean the code uses names this scan does not know.\n")

    out.append("## Product docs to read first\n")
    if not docs:
        out.append("- none found")
    for d in sorted(docs, key=lambda s: (s.count("/"), s))[:40]:
        out.append(f"- {d}")
    if len(docs) > 40:
        out.append(f"- ... and {len(docs) - 40} more")
    out.append("")

    r = routes(root)
    out.append(f"## Screens / routes ({len(r)})\n")
    for p in r[:80]:
        out.append(f"- {p}")
    if len(r) > 80:
        out.append(f"- ... and {len(r) - 80} more")
    out.append("")

    for law, signals in LAWS.items():
        out.append(f"## {law}\n")
        any_hit = False
        for label, _ in signals:
            files = hits[law][label]
            if not files:
                out.append(f"- **{label}**: none found")
                continue
            any_hit = True
            ranked = sorted(files.items(), key=lambda kv: -len(kv[1]))
            out.append(f"- **{label}**: {count(sum(len(v) for v in files.values()), 'hit')} in {count(len(files), 'file')}")
            for rel, rows in ranked[: args.max_files]:
                sample = "; ".join(f"L{n}: `{t.replace('`', '')}`" for n, t in rows[: args.lines])
                out.append(f"  - {rel} ({len(rows)}) {sample}")
            if len(ranked) > args.max_files:
                out.append(f"  - ... {len(ranked) - args.max_files} more files")
        if not any_hit:
            out.append("\n_No signals at all: this law is probably absent from the product._")
        out.append("")

    out.append(f"## User-facing copy worth reading ({len(copy)} lines from locale / strings files)\n")
    for rel, n, t in copy[:120]:
        out.append(f"- {rel}:{n} `{t.replace('`', '')}`")
    if len(copy) > 120:
        out.append(f"- ... {len(copy) - 120} more lines")

    text = "\n".join(out) + "\n"
    if args.out:
        Path(args.out).write_text(text, encoding="utf-8")
        print(f"wrote {args.out}")
    else:
        sys.stdout.write(text)
    if args.json:
        Path(args.json).write_text(json.dumps({k: {l: dict(v) for l, v in s.items()} for k, s in hits.items()}, indent=1), encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
