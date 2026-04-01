# Phase 2: Screen Analytics

Execute these steps in order:

0. Check if UXCam SDK is initialized. If not found, STOP and inform user: "UXCam SDK not detected. Please run integration_setup prompt first."

1. Detect app type, what the product offers, main screens and actions, and create list of 8-20 screens to tag.

2. Fetch resource: `uxcam_read_resource { "uri": "mcp://uxcam/docs/screen_tagging.md" }`

3. Check if screen tagging already exists:
   - If YES: Review current tags, suggest improvements if needed
   - If NO: Create tagging plan from documentation, show brief summary, ask "Continue with screen tagging?"

4. Execute plan using exact code from resources, validate tagged screens appear in dashboard.

5. Output brief summary of screens tagged, then:
   - State: "Next step: Phase 3 - Mask Sensitive Data"
   - State: "To continue: Call mask_sensitive_data prompt"

STOP after completion.