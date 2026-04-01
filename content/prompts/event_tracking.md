<!-- Version: v2 | Type: phase | Status: stable | Date: 2024-09-24 -->
# Phase 4: Event Tracking

Execute these steps in order:

0. Check if UXCam SDK is initialized. If not found, STOP and inform user: "UXCam SDK not detected. Please run integration_setup prompt first."

1. Identify key user actions (clicks, purchases, signups, searches) and business events to track.

2. Fetch resource: `uxcam_read_resource { "uri": "mcp://uxcam/docs/{{PLATFORM}}/latest/event_tracking.md" }`

3. Check if event tracking already exists:
   - If YES: Review current events, suggest improvements if needed
   - If NO: Create tracking plan from documentation, show brief summary, ask "Continue with event tracking?"

4. Execute plan using exact code from resources, validate events appear in dashboard.

5. Output brief summary of events tracked, then:
   - State: "Next step: Phase 5 - User Properties"
   - State: "To continue: Call user_properties prompt"

STOP after completion.