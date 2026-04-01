---
title: 'Flutter Event Tracking'
platform: flutter
phase: 4
prerequisites:
  - 'Foundation setup completed (Phase 1)'
template_variables:
  - project_type
last_updated: '2025-01-24'
version: '3.0'
---

# 📊 Event Tracking with UXCam

Screens tell you **where** users go; **events show what they do**. With well-chosen events (5-15 is ideal) plus descriptive properties, you can build funnels, spot drop-offs, and debug support tickets in minutes.

## Choose the Right Moments to Track

| Event type           | Why tag it?              | Typical name examples                |
| -------------------- | ------------------------ | ------------------------------------ |
| **Flow milestones**  | Build conversion funnels | `Signup_Started`, `Signup_Completed` |
| **Key feature use**  | Measure adoption         | `Video_Export`, `AR_Scan`            |
| **Errors / cancels** | Quantify friction        | `Payment_Failed`, `Upload_Cancelled` |
| **A/B exposure**     | Compare cohorts          | `Variant_Shown_A`                    |

> **Tip:** Too many events dilute insight and bloat dashboards—focus on what drives decisions.

## Send a Basic Event

```dart
import 'package:flutter_uxcam/flutter_uxcam.dart';

FlutterUxcam.logEvent('Signup_Started');
```

**Always Use Try-Catch for Reliability:**
```dart
try {
  FlutterUxcam.logEvent('Custom_Event');
} catch (error) {
  // Silent fail - never break app functionality for tracking
}
```

**Best Practices:**
* Use **PascalCase** or **snake_case**
* Store names as **constants** to prevent typos
* Names are **case-sensitive**: `signup_started` ≠ `Signup_Started`

## Add Context with Properties

Attach up to **20** key-value pairs to any event for richer analysis.

```dart
final properties = {
  'plan': 'pro',
  'source': 'google_ads',
  'price_cents': 1499,
};

try {
  FlutterUxcam.logEventWithProperties('Payment_Succeeded', properties);
} catch (error) { /* Silent fail */ }
```

### Property Rules & Types

| Rule | Reason |
| ---- | ------ |
| Keys are **case-sensitive** | `Plan` and `plan` create separate properties |
| Values: **String or Number only** | No support for objects/arrays |
| Avoid **PII** | Use hashed values or IDs to stay GDPR-safe |
| Stop at **20 properties** | Extras are discarded and a warning is logged |

**Supported Data Types:**
- String: `{ 'button_name': 'submit' }`
- Number: `{ 'count': 42 }`, `{ 'duration': 12.34 }`
- int/double accepted

## Implementation Patterns

### Button Press

```dart
ElevatedButton(
  onPressed: () {
    try {
      FlutterUxcam.logEvent('Add_To_Cart', {
        'product_id': product.id,
        'category': product.category,
        'price': product.price,
      });
    } catch (error) { /* Silent fail */ }

    addToCart(product);
  },
  child: Text('Add to Cart'),
)
```

### Navigation Events

```dart
void _navigateToDetail(Product product) {
  try {
    FlutterUxcam.logEvent('Product_Selected', {
      'product_id': product.id,
      'from_screen': 'product_list',
    });
  } catch (error) { /* Silent fail */ }

  Navigator.push(
    context,
    MaterialPageRoute(
      builder: (context) => ProductDetailScreen(product: product),
    ),
  );
}
```

### Form Submission

```dart
Future<void> _submitLogin(String email, String password) async {
  try {
    await login(email, password);

    FlutterUxcam.logEvent('Login_Succeeded', {
      'method': 'email',
    });

    Navigator.pushReplacementNamed(context, '/home');
  } catch (error) {
    FlutterUxcam.logEvent('Login_Failed', {
      'method': 'email',
      'error_code': error.code,
    });
  }
}
```

## Smart Events (Optional)

Enable automatic gesture tracking for Smart Events in dashboard.

```dart
import 'package:flutter_uxcam/flutter_uxcam.dart';

void main() {
  runApp(
    UXCamHandler(
      child: MyApp(),
    ),
  );
}
```

> **Note**: Wrap root widget with `UXCamHandler` to enable Smart Events feature.

## Automatic Events (No Code Needed)

| Auto event  | Fires when… |
| ----------- | ----------- |
| `Rage Tap`  | User taps ≥ 3 times within 300 ms at same coordinates |
| `UI Freeze` | Main thread blocked for ≥ 2 seconds |

Use these alongside your custom events for a complete picture.

## Privacy & Performance Guidelines

### Privacy Considerations
**Never include PII:**
- ❌ Email addresses, phone numbers, names
- ❌ User IDs traceable to individuals
- ❌ Exact location coordinates
- ✅ Generic categories, anonymous identifiers, feature names

### Performance Best Practices
- Don't track every micro-interaction
- Focus on meaningful user actions
- Batch related events when possible
- Use try-catch to prevent crashes

## Verify in 3 Minutes

1. Trigger the event in a **debug build** and wait for upload
2. Open **Dashboard → Events**
3. Confirm the new event and its properties appear
4. Play a session replay—the event pin should align with the exact moment

## Troubleshooting Cheat-Sheet

| Issue | Likely cause | Fix |
| ----- | ------------ | --- |
| Event missing | Name typo or called before SDK start | Use constants; ensure call occurs after init |
| Property not shown | Sent > 20 props or wrong type | Trim to 20; use String or Number only |
| Duplicate events | Called inside loops/retries | Add guards (e.g., send once per session) |
| Mixed-case duplicates | `Signup_started` vs `Signup_Started` | Standardize naming casing |
| App crashes | Missing try-catch | Wrap all UXCam calls in try-catch blocks |

## QA Checklist

* [ ] All custom events appear in **Events** and on session replays
* [ ] Properties display correct values, types, and casing
* [ ] No unwanted duplicates (case or spelling)
* [ ] Event pins align with the correct second in replay
* [ ] No PII present in names or properties
* [ ] App doesn't crash if UXCam fails (try-catch blocks)

Event tracking provides the behavioral data foundation for understanding your users and optimizing your app experience.