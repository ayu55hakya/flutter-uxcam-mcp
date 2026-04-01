# Phase 3: Privacy Protection

Execute these steps in order:

0. Check if UXCam SDK is initialized. If not found, STOP and inform user: "UXCam SDK not detected. Please run integration_setup prompt first."

1. Identify sensitive data types (passwords, emails, payment info, PII) and screens requiring protection.

2. Fetch resource: `uxcam_read_resource { "uri": "mcp://uxcam/docs/pii_occlusion.md" }`

3. Check if privacy protection already exists:
   - If YES: Review current occlusion, suggest improvements if needed
   - If NO: Create protection plan from documentation, show brief summary, ask "Continue with privacy setup?"

4. Execute plan using exact code from resources, validate occlusion works in test recording.

5. Output brief summary of protected elements, then:
   - State: "Next step: Phase 4 - Event Tracking"
   - State: "To continue: Call event_tracking prompt"

STOP after completion.