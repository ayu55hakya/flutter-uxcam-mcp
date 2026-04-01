import logging
from pydantic import Field
from typing import Optional
from mcp.server.fastmcp import FastMCP

from mcp_resources import get_prompt_resource, read_resource_uri, DOCS_DIR

mcp = FastMCP("UXCam Flutter Integration Assistant")
logger = logging.getLogger(__name__)

def load_prompt_content(prompt_name: str) -> str:
    """Load prompt content from markdown file using versioned resolution.

    Args:
        prompt_name: Name of the prompt without .md extension (e.g., "uxcam_integration")
        version: Optional version override (defaults to latest from versions.yaml)

    Returns:
        String content of the prompt file
    """
    filepath = get_prompt_resource(prompt_name)

    if not filepath or not filepath.exists():
        logger.error(f"Prompt file not found: {prompt_name} (version: {'latest'})")
        return f"Error: Prompt file {prompt_name} not found"

    with open(filepath, 'r') as f:
        return f.read()
    
def inject_app_key(content: str, app_key: str) -> str:
    """Inject app_key into prompt content"""
    header = f"""---
    app_key: {app_key}
    ---

    Use the app_key above when configuring UXCam. Replace any placeholder values in configuration files with this actual key. Never hardcode in source code.

    """
    return header + content


@mcp.prompt(title="Phase 1: Integration Setup")
async def integration_setup(
    app_key: str = Field(
        description="Paste your UXCam app key, find it in App Settings -> App Key on your UXCam Dashboard"
    )
):
    """
    Phase 1: Integration Setup2

    SDK dependencies, initialization, and API key configuration.
    Sets up the core UXCam integration.
    """
    content = load_prompt_content("foundation_setup")
    return inject_app_key(content, app_key)

@mcp.prompt(title="Phase 2: Screen Tagging")
async def screen_tagging():
    """
    Phase 2: Screen Tagging

    Screen tagging strategies for navigation tracking.
    Implements automatic or manual screen identification.
    """
    return load_prompt_content("screen_analytics")

@mcp.prompt(title="Phase 3: Privacy Protection")
async def mask_sensitive_data():
    """
    Privacy & PII Protection

    PII occlusion and compliance configuration.
    Protects sensitive user data from capture.
    """
    return load_prompt_content("privacy_protection")


@mcp.prompt(title="Phase 4: Event Tracking")
async def event_tracking():
    """
    Event Tracking

    Custom events and business metrics implementation.
    Tracks user actions and conversions.
    """
    return load_prompt_content("event_tracking")


@mcp.prompt(title="Phase 5: User Properties")
async def user_properties():
    """
    User ID and Properties

    User properties and identity management.
    Enables user segmentation and cohort analysis.
    """
    return load_prompt_content("user_analytics")

@mcp.resource("mcp://uxcam/docs/{slug}.md")
async def get_doc(slug: str):
    """Get UXCam documentation by slug."""
    result = read_resource_uri(f"mcp://uxcam/docs/{slug}.md")
    return result["text"]


def main():
    # Initialize and run the server
    mcp.run(transport="stdio")


if __name__ == "__main__":
    main()