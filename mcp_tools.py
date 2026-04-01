#!/usr/bin/env python3
# mcp_tools.py - Thin, read-only tools layer over UXCam MCP resources
# Works over HTTP (FastAPI MCP endpoint) and stdio (when registered there).
# No external dependencies beyond your existing mcp_resources module.

import logging
import re
from typing import List, Dict, Any, Optional, Tuple

from mcp_resources import read_resource_uri

logger = logging.getLogger(__name__)

def uxcam_read_resource(
    uri: str,
    include_code_blocks: bool = True,
    max_chars: Optional[int] = None,
    with_metadata: bool = True,
) -> Dict[str, Any]:
    """
    Read a UXCam MCP resource by URI and return content with metadata.

    Args:
        uri: mcp://uxcam/... URI
        include_code_blocks: Include extracted code blocks (if available)
        max_chars: Truncate returned text to this many chars (optional)
        with_metadata: Include metadata gathered from frontmatter/file

    Returns:
        {
          "uri": str,
          "mimeType": str,
          "text": str,
          "metadata": dict?,
          "code_blocks": [ {content, language, title, ...} ]?
        }
    """

    data = read_resource_uri(uri)

    text = data.get("text", "") or ""
    if isinstance(max_chars, int) and max_chars > 0 and len(text) > max_chars:
        text = text[:max_chars]

    result: Dict[str, Any] = {
        "uri": uri,
        "mimeType": data.get("mimeType", "text/plain"),
        "text": text,
    }

    if with_metadata:
        # Ensure metadata is a dict
        md = data.get("metadata", {})
        if not isinstance(md, dict):
            md = {}
        result["metadata"] = md

    if include_code_blocks and "code_blocks" in data:
        result["code_blocks"] = data["code_blocks"]

    return result


