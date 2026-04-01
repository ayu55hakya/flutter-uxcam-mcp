# Phase 1: Foundation Setup

Execute these steps in order:

1. Confirm that the project platform is flutter (Dart). If it is an unsupported platform, inform user and STOP. If fully supported, silently move on to the next step.

2. Fetch and read resource: `uxcam_read_resource { "uri": "mcp://uxcam/docs/bootstrap.md" }`

3. Check if UXCam integration already exists:

   - If YES: Review current setup against bootstrap.md requirements, suggest improvements if needed
   - If NO: Create implementation plan from bootstrap.md, show brief summary, ask "Continue with foundation setup?"

4. Present a short overview plan in 3-5 concise bullets and ask the user for confirmation before proceeding.

5. After user confirmation, execute the plan using exact code from resources, validate with build and logs.

6. When complete, output a brief summary of what was configured, then:
   - Suggest recording a test session and checking the UXCam dashboard
   - State: "Next step (required): Phase 2 - Screen Tagging"
   - State: "To continue: Call screen_tagging prompt"

STOP after completion message.
