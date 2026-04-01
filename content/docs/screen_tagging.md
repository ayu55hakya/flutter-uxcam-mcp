---
title: 'Flutter Screen Analytics'
platform: flutter
phase: screen_tagging
prerequisites:
  - 'Bootstrap setup completed'
  - 'enableAutomaticScreenNameTagging: false'
template_variables:
  - navigation_type
last_updated: '2025-01-24'
version: '3.0'
---

# 📱 Screen Analytics

Tag screens with meaningful names for heat maps, funnels, and journey analysis.

## Why Manual Tagging

> **Always use manual tagging** for Flutter. Automatic tagging is unreliable due to Flutter's navigation architecture.

```dart
// Always set in config
FlutterUxConfig config = FlutterUxConfig(
  userAppKey: 'YOUR_KEY',
  enableAutomaticScreenNameTagging: false, // Manual control
);
```

## Navigation Observer (Recommended)

### Setup FlutterUxcamNavigatorObserver

```dart
import 'package:flutter/material.dart';
import 'package:flutter_uxcam/flutter_uxcam.dart';

// Navigator 1.0
MaterialApp(
  navigatorObservers: [
    FlutterUxcamNavigatorObserver(),
  ],
  routes: {
    '/': (context) => HomeScreen(),
    '/profile': (context) => ProfileScreen(),
    '/settings': (context) => SettingsScreen(),
  },
)
```

### Navigator 2.0 (go_router)

```dart
import 'package:go_router/go_router.dart';
import 'package:flutter_uxcam/flutter_uxcam.dart';

final GoRouter router = GoRouter(
  observers: [
    FlutterUxcamNavigatorObserver(),
  ],
  routes: [
    GoRoute(
      path: '/',
      name: 'home',
      builder: (context, state) => HomeScreen(),
    ),
    GoRoute(
      path: '/profile',
      name: 'profile',
      builder: (context, state) => ProfileScreen(),
    ),
  ],
);
```

> **Note**: Navigator observer doesn't support bottom navigation or tab navigation. Use manual tagging for these.

## Manual Tagging (Alternative)

### Basic Pattern

```dart
import 'package:flutter_uxcam/flutter_uxcam.dart';

class HomeScreen extends StatefulWidget {
  @override
  _HomeScreenState createState() => _HomeScreenState();
}

class _HomeScreenState extends State<HomeScreen> {
  @override
  void initState() {
    super.initState();
    FlutterUxcam.tagScreenName('Home Screen');
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: Text('Home')),
      body: YourContent(),
    );
  }
}
```

### Bottom Navigation

```dart
class MainScreen extends StatefulWidget {
  @override
  _MainScreenState createState() => _MainScreenState();
}

class _MainScreenState extends State<MainScreen> {
  int _currentIndex = 0;

  final List<String> _screenNames = [
    'Home Tab',
    'Search Tab',
    'Profile Tab',
  ];

  void _onTabTapped(int index) {
    setState(() {
      _currentIndex = index;
      FlutterUxcam.tagScreenName(_screenNames[index]);
    });
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      body: IndexedStack(
        index: _currentIndex,
        children: [
          HomeTab(),
          SearchTab(),
          ProfileTab(),
        ],
      ),
      bottomNavigationBar: BottomNavigationBar(
        currentIndex: _currentIndex,
        onTap: _onTabTapped,
        items: [
          BottomNavigationBarItem(icon: Icon(Icons.home), label: 'Home'),
          BottomNavigationBarItem(icon: Icon(Icons.search), label: 'Search'),
          BottomNavigationBarItem(icon: Icon(Icons.person), label: 'Profile'),
        ],
      ),
    );
  }
}
```

## Navigation Framework Support

| Framework | Setup | Notes |
|-----------|-------|-------|
| **Navigator 1.0** | Add observer to navigatorObservers | Works well |
| **Navigator 2.0** | Add observer to router | Works with go_router |
| **Bottom Nav** | Manual tagging in onTap | Observer doesn't support |
| **Tab Views** | Manual tagging in TabController listener | Observer doesn't support |

## Screen Naming

```dart
// ✅ Good names
FlutterUxcam.tagScreenName('Home Screen');
FlutterUxcam.tagScreenName('Product Details');
FlutterUxcam.tagScreenName('Checkout Payment');

// ❌ Avoid
FlutterUxcam.tagScreenName('HomeScreen'); // Technical
FlutterUxcam.tagScreenName('Screen1');    // Generic
FlutterUxcam.tagScreenName('/');          // Route path
```

## Common Patterns

### Dialog/Modal

```dart
void _showDialog() {
  showDialog(
    context: context,
    builder: (context) {
      FlutterUxcam.tagScreenName('Confirmation Dialog');
      return AlertDialog(
        title: Text('Confirm'),
        content: Text('Are you sure?'),
      );
    },
  );
}
```

### Dynamic Screens

```dart
class ProductDetailScreen extends StatefulWidget {
  final String productId;

  ProductDetailScreen({required this.productId});

  @override
  _ProductDetailScreenState createState() => _ProductDetailScreenState();
}

class _ProductDetailScreenState extends State<ProductDetailScreen> {
  @override
  void initState() {
    super.initState();
    FlutterUxcam.tagScreenName('Product Detail - ${widget.productId}');
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: Text('Product Details')),
      body: YourContent(),
    );
  }
}
```

## Common Issues

| Issue | Cause | Fix |
|-------|-------|-----|
| **Missing screens** | Observer not added | Add FlutterUxcamNavigatorObserver |
| **Bottom nav not tracked** | Observer limitation | Use manual tagging in onTap |
| **0-second durations** | Rapid navigation | Normal for quick transitions |
| **Route paths as names** | No route names set | Set name property on routes |

## Limitations

⚠️ **Navigator Observer Limitations:**
- Does NOT support bottom navigation
- Does NOT support tab navigation
- Does NOT support PageView
- Use manual tagging for these cases

## Checklist

- [ ] Navigator observer added OR manual tagging implemented
- [ ] All major screens tagged
- [ ] Bottom nav/tabs manually tagged if used
- [ ] Screen names are descriptive
- [ ] No 0-second durations on main screens
- [ ] Route names set for automatic tracking