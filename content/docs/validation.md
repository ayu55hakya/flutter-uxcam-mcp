---
title: 'Flutter Integration Validation'
platform: flutter
phase: validation
prerequisites:
  - 'All 5 phases implemented'
  - 'Dashboard access'
  - 'Test devices'
template_variables:
  - project_type
last_updated: '2025-01-24'
version: '3.0'
---

# ✅ Validation & Testing

Verify your UXCam Flutter integration is working correctly across all phases.

## Test Matrix

| Platform | Device | Build | Network |
|----------|--------|-------|---------|
| **iOS** | iPhone 15 | Debug + Release | Wi-Fi |
| **Android** | Pixel 8 | Debug + Release | 5G |
| **iOS** | iPad | Release | Wi-Fi |
| **Android** | Samsung S21 | Release | 4G |

## Phase Checklists

### Phase 1: Bootstrap

| Check | How to Verify | ✓ |
|-------|---------------|---|
| SDK starts | `optIntoSchematicRecordings()` called first | ☐ |
| Init in StatefulWidget | Check initState() implementation | ☐ |
| Session uploads | Session appears in dashboard ≤ 5 min | ☐ |
| Performance OK | No lag on app start | ☐ |

### Phase 2: Screens

| Check | How to Verify | ✓ |
|-------|---------------|---|
| Screens named | Dashboard timeline shows names | ☐ |
| Navigator observer | Added to navigatorObservers | ☐ |
| Bottom nav tagged | Manual tagging implemented if used | ☐ |
| No 0s durations | Check timeline durations | ☐ |

### Phase 3: Privacy

| Check | How to Verify | ✓ |
|-------|---------------|---|
| OccludeWrapper used | Sensitive widgets wrapped | ☐ |
| Passwords hidden | Play recording → verify occlusion | ☐ |
| Credit cards hidden | Check payment form protection | ☐ |
| Dashboard rules set | Screen-level privacy configured | ☐ |

### Phase 4: Events

| Check | How to Verify | ✓ |
|-------|---------------|---|
| Events fire | Dashboard → Events tab | ☐ |
| Properties correct | Inspect event details | ☐ |
| ≤ 20 properties | Count in dashboard | ☐ |
| Try-catch used | Verify error handling | ☐ |

### Phase 5: Users

| Check | How to Verify | ✓ |
|-------|---------------|---|
| Identity set | Console log after login | ☐ |
| Sessions merge | Dashboard → Users → Search | ☐ |
| Properties stored | Check user profile | ☐ |
| ≤ 100 properties | Count in dashboard | ☐ |

## Console Commands

```bash
# Run Flutter app
flutter run

# Run with environment variable
flutter run --dart-define=UXCAM_API_KEY=your_key

# Build for testing
flutter build ios
flutter build apk
flutter build appbundle

# Check logs (iOS)
flutter logs | grep -i uxcam

# Check logs (Android)
adb logcat | grep -i uxcam
```

## Production KPIs

| Metric | Target | Where |
|--------|--------|-------|
| Session capture | ≥ 95% | Dashboard → App Stats |
| Crash increase | ≤ 0.1% | Crash reporting tool |
| PII incidents | 0 | Manual spot checks |
| Event delay | < 5 min | Dashboard → Events |

## Troubleshooting

| Issue | Cause | Fix |
|-------|-------|-----|
| No sessions | Wrong API key | Verify key in config |
| Init fails | Not in StatefulWidget | Move to initState() |
| Missing optInto call | Forgot schematic recordings | Add before config |
| Black screens | optInto not called | Call before startWithConfiguration |
| Widgets not occluded | OccludeWrapper not imported | Import flutter_uxcam |
| Bottom nav not tracked | Navigator observer limitation | Use manual tagging |
| Events missing | Called before init | Ensure SDK started first |

## Flutter-Specific Checks

### Initialization Order

```dart
// ✅ Correct order
void initState() {
  super.initState();
  FlutterUxcam.optIntoSchematicRecordings();    // 1. First
  FlutterUxConfig config = FlutterUxConfig(     // 2. Second
    userAppKey: 'KEY',
    enableAutomaticScreenNameTagging: false,
  );
  FlutterUxcam.startWithConfiguration(config);  // 3. Third
}
```

### OccludeWrapper Verification

```dart
// Verify OccludeWrapper is working
import 'package:flutter_uxcam/flutter_uxcam.dart';

OccludeWrapper(
  child: TextField(/* sensitive field */),
)
```

### Navigator Observer

```dart
// Verify observer is added
MaterialApp(
  navigatorObservers: [
    FlutterUxcamNavigatorObserver(), // Must be present
  ],
  // ...
)
```

## Pre-Release Checklist

- [ ] All phases validated
- [ ] Both iOS & Android tested
- [ ] StatefulWidget initialization verified
- [ ] `optIntoSchematicRecordings()` called first
- [ ] `enableAutomaticScreenNameTagging: false` set
- [ ] OccludeWrapper on all sensitive widgets
- [ ] Navigator observer added OR manual tagging implemented
- [ ] 95% capture rate in testing
- [ ] Privacy compliance verified
- [ ] Try-catch on all UXCam calls

**✅ Ready for production** when all checks pass.