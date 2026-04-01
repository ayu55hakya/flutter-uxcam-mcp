<!-- Version: v2 | Type: phase | Status: stable | Date: 2024-09-24 -->
# Phase 5: User Analytics

Execute these steps in order:

0. Check if UXCam SDK is initialized. If not found, STOP and inform user: "UXCam SDK not detected. Please run integration_setup prompt first."

1. Identify user properties to track (user ID, email, subscription level, cohort, custom attributes).

2. Fetch resource: `uxcam_read_resource { "uri": "mcp://uxcam/docs/{{PLATFORM}}/latest/user_analytics.md" }`

3. Check if user tracking already exists:
   - If YES: Review current properties, suggest improvements if needed
   - If NO: Create tracking plan from documentation, show brief summary, ask "Continue with user analytics?"

4. Execute plan using exact code from resources, validate user properties appear in dashboard.

5. Output brief summary of user properties configured, then:
   - State: "UXCam integration complete! All 5 phases implemented."
   - State: "Record a test session to verify full setup in dashboard."

STOP after completion.