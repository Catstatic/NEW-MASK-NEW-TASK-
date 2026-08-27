# Physics Lab — Android APK + home-screen widget

This is a **real Android app** (not “Add to Home Screen”).
It opens the same lab in a full-screen WebView and puts:

- its **own icon** in the app drawer and on the home screen
- an optional **widget** (4×1) you can long-press on the home screen → Widgets → Physics Lab

## What you need on your PC

1. [Android Studio](https://developer.android.com/studio) (free)
2. This `PhysicsLabApp` folder
3. Your lab URL **or** the HTML file

## Point the app at your lab

Edit `app/src/main/java/in/csirlab/physics/MainActivity.java`:

```java
// After GitHub Pages is live, put that https URL here:
static final String LAB_URL = "https://YOURUSER.github.io/YOURREPO/";
```

Until then it loads a local copy if you put the HTML here:

`app/src/main/assets/index.html`

(Copy `CSIR_GATE_Tracker_Physics_Lab.html` and rename it `index.html`. APK will be ~50 MB.)

## Build the APK

1. Open Android Studio → **Open** → this `PhysicsLabApp` folder
2. Let Gradle sync
3. **Build → Build Bundle(s) / APK(s) → Build APK(s)**
4. APK path: `app/build/outputs/apk/debug/app-debug.apk`
5. Copy that file to the phone → open it → Allow unknown apps → Install

For a release APK: **Build → Generate Signed App Bundle / APK**.

## Put the widget on the home screen

1. Install and open the app once (so Android registers the widget)
2. Long-press empty home screen → **Widgets**
3. **Physics Lab** → drag the 2×1 tile out
4. Tap the widget → opens the app

The tile shows **today’s hours / tasks** when the lab saves a day (the HTML calls `LabNative.updateWidget`). Until then it shows “Open the lab”.

## Permissions

- **Internet** — load the site
- **Microphone** — Ultron / Heyli

## Sync with desktop

The APK is a window on the **same website**. Progress syncs only if Cloud Lab (or later GitHub + locker) is on. The widget does not replace that.

## iPhone

This project is **Android only**. iPhone = Add to Home Screen from Safari, or a separate iOS wrapper later.
