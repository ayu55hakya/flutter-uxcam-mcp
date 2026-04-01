---
title: 'Flutter User Analytics'
platform: flutter
phase: 5
prerequisites:
  - 'Foundation setup completed (Phase 1)'
template_variables:
  - user_type
last_updated: '2025-01-24'
version: '3.0'
---

# 👤 User Identity & Properties

Link sessions across devices and segment users by attributes like plan type, role, or acquisition source.

## Privacy First

By default, UXCam assigns a random alias per install. Override it **only** when you have a stable internal ID. Skip email/phone unless you have a signed DPA.

## Set User Identity

```dart
import 'package:flutter_uxcam/flutter_uxcam.dart';

// After successful login
FlutterUxcam.setUserIdentity('user_12345');
```

**When to Call:**
- After user authentication succeeds
- When you have a stable, internal user ID
- Before any user-specific data collection

**What NOT to use:**
- ❌ Email addresses (unless DPA signed)
- ❌ Phone numbers (unless DPA signed)
- ❌ Random/generated IDs (UXCam already does this)
- ✅ Internal database user IDs
- ✅ Hashed identifiers

## Add User Properties

Attach up to **100** properties to enrich user profiles and enable segmentation.

```dart
// Set a single property
FlutterUxcam.setUserProperty('subscription_plan', 'pro');
FlutterUxcam.setUserProperty('account_age_days', '45');
FlutterUxcam.setUserProperty('is_premium', 'true');
```

> **Note**: Flutter accepts String or Number values for properties.

### Property Limits

| Limit | Value | Notes |
|-------|-------|-------|
| **Properties per user** | ≤ 100 | Excess ignored |
| **Property key length** | ≤ 32 chars | Longer truncated |
| **Property value length** | ≤ 512 chars | Longer truncated |
| **Property types** | String or Number | Objects not supported |

### Common Properties

```dart
// Subscription & monetization
FlutterUxcam.setUserProperty('plan', 'premium');
FlutterUxcam.setUserProperty('lifetime_value', '299');
FlutterUxcam.setUserProperty('trial_active', 'true');

// User segmentation
FlutterUxcam.setUserProperty('role', 'admin');
FlutterUxcam.setUserProperty('company_size', 'enterprise');
FlutterUxcam.setUserProperty('industry', 'healthcare');

// Acquisition
FlutterUxcam.setUserProperty('source', 'google_ads');
FlutterUxcam.setUserProperty('campaign', 'summer_2024');
FlutterUxcam.setUserProperty('signup_date', '2024-01-15');
```

## Implementation Patterns

### Post-Login

```dart
Future<void> handleLogin(UserData userData) async {
  try {
    // Set user identity
    FlutterUxcam.setUserIdentity(userData.userId);

    // Set key properties
    FlutterUxcam.setUserProperty('plan', userData.subscriptionPlan);
    FlutterUxcam.setUserProperty('role', userData.role);
    FlutterUxcam.setUserProperty('signup_date', userData.createdAt);
  } catch (error) {
    // Silent fail - don't break login flow
  }
}
```

### Profile Update

```dart
void handleProfileUpdate(Map<String, String> updates) {
  try {
    updates.forEach((key, value) {
      FlutterUxcam.setUserProperty(key, value);
    });
  } catch (error) {
    // Silent fail
  }
}
```

### Guest vs Authenticated

```dart
void handleUserState(User user) {
  if (user.isAuthenticated) {
    // Authenticated user
    FlutterUxcam.setUserIdentity(user.id);
    FlutterUxcam.setUserProperty('user_type', 'authenticated');
    FlutterUxcam.setUserProperty('plan', user.plan);
  } else {
    // Guest - UXCam already assigns random ID
    FlutterUxcam.setUserProperty('user_type', 'guest');
    // Don't call setUserIdentity - let UXCam use its automatic ID
  }
}
```

## Cross-Device Tracking

When a user logs in on multiple devices with the same ID, all sessions merge in the dashboard:

```dart
// Device 1 (iPhone)
FlutterUxcam.setUserIdentity('user_12345');

// Device 2 (Android tablet)
FlutterUxcam.setUserIdentity('user_12345');

// Dashboard shows unified view across both devices
```

## Privacy Guidelines

**Never include PII without DPA:**
- ❌ Email addresses
- ❌ Phone numbers
- ❌ Full names
- ❌ Home addresses
- ❌ Government IDs

**Safe to include:**
- ✅ Internal user IDs
- ✅ Plan types / tiers
- ✅ Roles / permissions
- ✅ Anonymous segments
- ✅ Feature flags

## Best Practices

```dart
// ✅ Good - internal ID
FlutterUxcam.setUserIdentity('user_12345');

// ❌ Bad - PII
FlutterUxcam.setUserIdentity('john.doe@email.com');

// ✅ Good - categorical data
FlutterUxcam.setUserProperty('plan', 'premium');

// ❌ Bad - PII
FlutterUxcam.setUserProperty('email', 'john@email.com');
```

## Troubleshooting

| Issue | Cause | Fix |
|-------|-------|-----|
| Sessions not merging | Different IDs used | Use same ID across all devices |
| Property not showing | Wrong data type | Use String or Number |
| Property truncated | Too long | Keep ≤ 512 chars |
| Missing properties | Called before init | Ensure UXCam initialized first |

## QA Checklist

* [ ] `setUserIdentity()` called after login
* [ ] User ID is stable internal identifier (not email)
* [ ] Key properties set (plan, role, etc.)
* [ ] Properties ≤ 100 per user
* [ ] No PII in properties
* [ ] Cross-device sessions merge correctly

User identity and properties enable powerful segmentation and cross-device tracking while maintaining privacy compliance.