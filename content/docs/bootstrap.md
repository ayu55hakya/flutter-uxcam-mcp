---
title: 'Flutter SDK Setup'
platform: flutter
phase: bootstrap
prerequisites:
  - 'Flutter 3.0+'
  - 'Dart 2.17+'
  - 'UXCam account with API key'
template_variables:
  - project_type
last_updated: '2025-01-24'
version: '3.0'
---

# 🦋 SDK Setup & Initialization

Get UXCam running in your Flutter app with session recording and analytics.

## Installation

```bash
# Add package
flutter pub add flutter_uxcam

# This updates pubspec.yaml automatically
# dependencies:
#   flutter_uxcam: ^x.x.x
```

## Initialization

> **Critical**: Initialize in `StatefulWidget.initState()`, not in `main()`.

### Basic Setup

```dart
import 'package:flutter/material.dart';
import 'package:flutter_uxcam/flutter_uxcam.dart';

void main() => runApp(MyApp());

class MyApp extends StatefulWidget {
  @override
  _MyAppState createState() => _MyAppState();
}

class _MyAppState extends State<MyApp> {
  @override
  void initState() {
    super.initState();
    _initializeUXCam();
  }

  void _initializeUXCam() {
    // Required for screen recording
    FlutterUxcam.optIntoSchematicRecordings();

    // Configure
    FlutterUxConfig config = FlutterUxConfig(
      userAppKey: 'YOUR_API_KEY',
      enableAutomaticScreenNameTagging: false, // Always false - manual recommended
    );

    // Start
    FlutterUxcam.startWithConfiguration(config);
  }

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      title: 'Flutter Demo',
      home: MyHomePage(),
    );
  }
}
```

### With Environment Variables

```dart
// Secure API key pattern
void _initializeUXCam() {
  const apiKey = String.fromEnvironment(
    'UXCAM_API_KEY',
    defaultValue: '',
  );

  if (apiKey.isNotEmpty) {
    FlutterUxcam.optIntoSchematicRecordings();

    FlutterUxConfig config = FlutterUxConfig(
      userAppKey: apiKey,
      enableAutomaticScreenNameTagging: false,
    );

    FlutterUxcam.startWithConfiguration(config);
  }
}
```

```bash
# Run with environment variable
flutter run --dart-define=UXCAM_API_KEY=your_key_here
```

## Verification

### Quick Test

1. Launch app with UXCam initialized
2. Navigate through 2-3 screens (30+ seconds)
3. Background the app (home button)
4. Wait 60 seconds
5. Check dashboard for new session

### Debug Output

```dart
// Enable for development
void _initializeUXCam() {
  FlutterUxcam.optIntoSchematicRecordings();

  FlutterUxConfig config = FlutterUxConfig(
    userAppKey: apiKey,
    enableAutomaticScreenNameTagging: false,
  );

  FlutterUxcam.startWithConfiguration(config);

  // Verify in console
  print('UXCam initialized');
}
```

## Configuration Options

```dart
FlutterUxConfig(
  userAppKey: String,                      // Required - your API key
  enableAutomaticScreenNameTagging: false, // Always false - manual recommended
  occlusions: List<dynamic>,               // Optional - privacy rules
)
```

## Common Issues

| Issue | Solution |
|-------|----------|
| No sessions appear | Verify API key, ensure app backgrounds |
| Recording not working | Call `optIntoSchematicRecordings()` before config |
| Init fails | Use StatefulWidget.initState(), not main() |
| Black screens | Ensure optIntoSchematicRecordings() called first |

## Initialization Requirements

⚠️ **Critical Order:**
1. Use `StatefulWidget.initState()` (not main())
2. Call `optIntoSchematicRecordings()` first
3. Create config with `enableAutomaticScreenNameTagging: false`
4. Call `startWithConfiguration(config)`

## Platform-Specific

### iOS

No additional configuration needed - works out of the box.

### Android

If using ProGuard/R8:

```proguard
# android/app/proguard-rules.pro
-keep class com.uxcam.** { *; }
-keep class com.rnuxcam.** { *; }
```

## Checklist

- [ ] Package installed via `flutter pub add`
- [ ] Initialized in StatefulWidget.initState()
- [ ] `optIntoSchematicRecordings()` called before config
- [ ] `enableAutomaticScreenNameTagging: false` set
- [ ] Session appears in dashboard
- [ ] No initialization errors

Your Flutter app now records sessions. Continue to [screen_tagging.md](screen_tagging.md) for screen analytics.