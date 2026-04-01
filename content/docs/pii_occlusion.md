---
title: 'Flutter Privacy Protection'
platform: flutter
phase: pii_occlusion
prerequisites:
  - 'Screen tagging completed'
  - 'Screen names defined'
template_variables:
  - privacy_level
last_updated: '2025-01-24'
version: '3.0'
---

# 🔒 Privacy Protection

Protect sensitive user data in recordings for GDPR/CCPA compliance.

## Flutter-Specific: No Auto-Protection

⚠️ **Critical**: Unlike iOS/Android, Flutter has **NO automatic protection**. You must manually protect sensitive widgets.

## OccludeWrapper Widget (Preferred)

Flutter's unique solution for view-level occlusion.

### Basic Usage

```dart
import 'package:flutter_uxcam/flutter_uxcam.dart';

// Wrap sensitive widget
OccludeWrapper(
  child: TextField(
    decoration: InputDecoration(labelText: 'Password'),
    obscureText: true,
  ),
)
```

### Multiple Sensitive Fields

```dart
class LoginForm extends StatelessWidget {
  @override
  Widget build(BuildContext context) {
    return Column(
      children: [
        // Email - might need occlusion depending on privacy policy
        OccludeWrapper(
          child: TextField(
            decoration: InputDecoration(labelText: 'Email'),
          ),
        ),
        SizedBox(height: 16),
        // Password - always occlude
        OccludeWrapper(
          child: TextField(
            decoration: InputDecoration(labelText: 'Password'),
            obscureText: true,
          ),
        ),
        SizedBox(height: 16),
        // Credit card - always occlude
        OccludeWrapper(
          child: TextField(
            decoration: InputDecoration(labelText: 'Card Number'),
            keyboardType: TextInputType.number,
          ),
        ),
      ],
    );
  }
}
```

### Occlude Complex Widgets

```dart
// Occlude entire form section
OccludeWrapper(
  child: Column(
    children: [
      TextField(/* SSN */),
      TextField(/* Bank Account */),
      TextField(/* Routing Number */),
    ],
  ),
)

// Occlude ListView with sensitive data
OccludeWrapper(
  child: ListView.builder(
    itemCount: sensitiveItems.length,
    itemBuilder: (context, index) {
      return ListTile(title: Text(sensitiveItems[index]));
    },
  ),
)
```

## Dashboard Configuration (Screen-Level)

Prefer dashboard rules for entire screens.

### Configuration Steps

1. Go to **App Settings → Video Recording Privacy**
2. Set screen rules:
   - **Blur**: Login Screen, Payment Screen
   - **Overlay**: Extreme cases only
3. Configure blur radius (10-15 recommended)
4. Optionally enable gesture recording

## SDK Screen Protection (If Needed)

### Screen Blur

```dart
import 'package:flutter_uxcam/uxblur.dart';

FlutterUXBlur blur = FlutterUXBlur(
  blurRadius: 10,
  blurType: BlurType.gaussian,
  hideGestures: false, // Keep gesture insights
  screens: ['Login Screen', 'Payment Screen'],
);

FlutterUxcam.applyOcclusion(blur);
```

### Configuration Time

```dart
// Apply during initialization
FlutterUxConfig config = FlutterUxConfig(
  userAppKey: 'YOUR_KEY',
  enableAutomaticScreenNameTagging: false,
  occlusions: [blur], // List of blur/overlay configs
);

FlutterUxcam.startWithConfiguration(config);
```

### Runtime Control

```dart
// Apply when entering sensitive screen
void _enterSensitiveScreen() {
  FlutterUXBlur blur = FlutterUXBlur(
    blurRadius: 10,
    hideGestures: false,
  );
  FlutterUxcam.applyOcclusion(blur);
}

// Remove when leaving
void _exitSensitiveScreen() {
  FlutterUxcam.removeOcclusion(blur);
}
```

## Protection Strategy

| Approach | When to Use | Maintenance |
|----------|-------------|-------------|
| **OccludeWrapper** | Specific sensitive widgets | Preferred - targeted |
| **Dashboard blur** | Entire sensitive screens | Good - no code changes |
| **SDK blur** | Dynamic screen-level needs | Use sparingly |

## Sensitive Data Checklist

**Always Protect:**
- Passwords (even with obscureText)
- Credit card numbers, CVV
- Social security numbers, government IDs
- Bank account numbers
- Private messages, personal notes

**Consider Protecting:**
- Email addresses (if privacy policy requires)
- Phone numbers (if privacy policy requires)
- Home addresses

## Common Patterns

### Payment Form

```dart
class PaymentForm extends StatelessWidget {
  @override
  Widget build(BuildContext context) {
    return Column(
      children: [
        OccludeWrapper(
          child: TextField(
            decoration: InputDecoration(labelText: 'Card Number'),
            keyboardType: TextInputType.number,
          ),
        ),
        Row(
          children: [
            Expanded(
              child: OccludeWrapper(
                child: TextField(
                  decoration: InputDecoration(labelText: 'Exp Date'),
                ),
              ),
            ),
            SizedBox(width: 16),
            Expanded(
              child: OccludeWrapper(
                child: TextField(
                  decoration: InputDecoration(labelText: 'CVV'),
                  keyboardType: TextInputType.number,
                ),
              ),
            ),
          ],
        ),
      ],
    );
  }
}
```

### Conditional Occlusion

```dart
class ProfileField extends StatelessWidget {
  final String label;
  final bool isSensitive;

  ProfileField({required this.label, this.isSensitive = false});

  @override
  Widget build(BuildContext context) {
    Widget textField = TextField(
      decoration: InputDecoration(labelText: label),
    );

    return isSensitive
        ? OccludeWrapper(child: textField)
        : textField;
  }
}
```

## Common Issues

| Issue | Fix |
|-------|-----|
| Widget not occluded | Ensure OccludeWrapper imported and wrapping widget |
| Entire screen obscured | Use OccludeWrapper on specific widgets, not whole Scaffold |
| Performance impact | Only wrap necessary widgets, not entire layouts |

## Priority Approach

1. **First**: Use OccludeWrapper for specific sensitive widgets
2. **Second**: Dashboard screen-level blur for mixed content
3. **Third**: SDK blur for dynamic needs
4. **Last**: Overlay (avoid - blocks all visibility)

## Checklist

- [ ] OccludeWrapper imported from flutter_uxcam
- [ ] Password fields wrapped
- [ ] Credit card fields wrapped
- [ ] Dashboard rules configured for sensitive screens
- [ ] No PII visible in test recordings
- [ ] Only sensitive widgets wrapped (not entire layouts)