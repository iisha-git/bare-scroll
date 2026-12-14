# Bare Scroll

A free, open-to-everyone Android app that blocks the endless-scroll parts of social apps while leaving the useful parts alone.

> Status: early build. The app compiles and runs, and shows the first two onboarding screens with sample numbers. Blocking is not built yet. The planning docs in this repo are updated as the design settles.

## What it does

- Blocks Reels, Shorts and Spotlight, not the whole app.
- Blocks chosen YouTube channels, so the rest of YouTube stays usable.
- Blocks any website the user adds.
- Focus sessions with a timer and a locked mode.
- Emergency unlock that makes you wait before it opens.
- A welcome that shows time spent today and what it adds up to over a year (clearly labelled as a projection).

## Open it in Android Studio

Prerequisites:

- Android Studio, any version that supports AGP 8.5.2.
- JDK 17. Android Studio bundles one, and the Gradle build needs it.
- Android SDK Platform 34 and Build-Tools 34.0.0, installed from the SDK Manager.

Steps:

1. File > Open, and pick this folder, the one that contains `settings.gradle.kts`.
2. Let Gradle sync. The first sync downloads Gradle 8.7, pinned in `gradle/wrapper/gradle-wrapper.properties`, plus the dependencies.
3. Pick an emulator or a phone running Android 8.0 (API 26) or newer, and press Run.

No API keys and no `local.properties` are needed. Android Studio writes the SDK path itself. If you build from a terminal instead, set `ANDROID_HOME` or add `sdk.dir` to `local.properties`.

## Build from the terminal

```bash
./gradlew assembleDebug
```

The APK lands at `app/build/outputs/apk/debug/app-debug.apk`. JDK 17 has to be the JDK Gradle runs on.

Checked on 14 December 2026: from a clean clone, with JDK 17 and Android SDK 34, this command finishes with `BUILD SUCCESSFUL` and writes a 9.4 MB `app-debug.apk`. The first run downloads Gradle 8.7 and the dependencies, so it takes a few minutes.

## Where things are

| Path | What it is |
|---|---|
| `app/src/main/java/com/barescroll/app/MainActivity.kt` | App entry point. Sets the theme and opens the onboarding screen. |
| `app/src/main/java/com/barescroll/app/onboarding/OnboardingScreen.kt` | The onboarding screens that exist today. |
| `app/src/main/java/com/barescroll/app/ui/theme/Theme.kt` | Black, white and grey theme. |
| `gradle/libs.versions.toml` | Version catalog: AGP, Kotlin, Compose and library versions in one place. |
| `gradlew`, `gradlew.bat`, `gradle/wrapper/` | Gradle 8.7 wrapper, so the project builds without a local Gradle install. |
| `design/onboarding/` | The sixteen-screen onboarding design: the generator that holds the copy and timing, the sixteen stills at 1080x2400, the walkthrough video, and a README for regenerating it. Not app code. |
| `app/build.gradle.kts` | App module: SDK levels, Compose, dependencies. |

## What is built, and what is only design

Built and running today: the project shell and the first two onboarding screens,
time used today and the year at that pace as a 60-square grid, both with sample
numbers labelled as samples on screen. Nothing else in the app is written,
blocking included.

Only design: the rest of the sixteen-screen onboarding. The frames and the
walkthrough film are in `design/onboarding/`, and `SCREENS_AND_FLOWS.md` is the
written spec. The turn, the first limit, the four permission screens, the
channel and site pickers and the closing screen are not drawn in `app/src` yet,
so the app opens on two screens, not sixteen. That is the next build job, not a
build fault.

## Documents

| File | Purpose |
|---|---|
| [PRODUCT_OVERVIEW.md](PRODUCT_OVERVIEW.md) | Problem, audience, principles, scope |
| [FEATURES.md](FEATURES.md) | Feature list with priorities |
| [ARCHITECTURE.md](ARCHITECTURE.md) | System design and modules |
| [BLOCKING_APPROACH.md](BLOCKING_APPROACH.md) | How blocking works on Android, risks, fallbacks |
| [ROADMAP.md](ROADMAP.md) | Phases and exit criteria |
| [PRIVACY.md](PRIVACY.md) | Data handling and permissions |
| [TECH_STACK.md](TECH_STACK.md) | Languages, libraries, tooling |
| [SCREENS_AND_FLOWS.md](SCREENS_AND_FLOWS.md) | Screens, navigation, visual direction |
| [DATA_MODEL.md](DATA_MODEL.md) | Local storage schema |
| [TEST_PLAN.md](TEST_PLAN.md) | How each feature is verified |
| [DECISIONS.md](DECISIONS.md) | Decision log |

## Build stack

Kotlin 2.0.20, Jetpack Compose (BOM 2024.09.00) with Material 3, AGP 8.5.2, Gradle 8.7. minSdk 26, compileSdk and targetSdk 34.

## Principles

Free for everyone. Private by default: everything stays on the device. Honest numbers: no inflated claims. Calm design: black, white and grey.
