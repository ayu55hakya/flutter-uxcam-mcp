from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any, Optional, Dict, Tuple, List
from urllib.parse import urlparse
import yaml
import re

PROJECT_ROOT = Path(__file__).parent
CONTENT_DIR = PROJECT_ROOT / "content"
PROMPTS_DIR = CONTENT_DIR / "prompts"
DOCS_DIR = CONTENT_DIR / "docs"

def _split_uri(uri: str):
    """Split URI into parsed components and path segments."""
    p = urlparse(uri)
    segs = [s for s in p.path.split('/') if s]
    return p, segs


def get_prompt_resource(prompt_name: str) -> Optional[Path]:
    """Resolve prompt file path.

    Args:
        prompt_name: Name of the prompt (e.g., "uxcam_integration", "foundation_setup")

    Returns:
        Path to the prompt file if found, None otherwise
    """
    path = PROMPTS_DIR / f"{prompt_name}.md"
    if path.exists():
        return path
    return None

def read_resource_uri(uri: str) -> Dict[str, Any]:
    """Read a resource by MCP URI and return a dict with mimeType and text.

    Raises FileNotFoundError if the resource cannot be located.
    """
    import logging
    logger = logging.getLogger(__name__)
    logger.info(f"📖 MCP Resource Access: {uri}")
    
    # Enhanced logging for resource type and content size
    p, segs = _split_uri(uri)
    if p.scheme != "mcp" or p.netloc != "uxcam":
        raise FileNotFoundError(f"Unsupported URI authority: {uri}")

    resource_type = "Unknown"
    if segs and segs[0] == "docs":
        resource_type = "Documentation"
        # docs/{slug}.md
        if len(segs) >= 2:
            filename = segs[1]
            slug = filename[:-3] if filename.endswith(".md") else filename

            res = get_doc_resource(slug)
            if not res:
                raise FileNotFoundError(f"Not found: {uri}")
            content_text = res.content.decode("utf-8", errors="ignore")
            logger.debug(f"📄 {resource_type} loaded: /{slug} ({len(content_text)} chars)")
            
            # Extract code blocks for consistent LLM delivery
            code_blocks = _extract_code_blocks_from_markdown(content_text)
            result = {"mimeType": res.mime_type, "text": content_text}
            
            if code_blocks:
                result["code_blocks"] = code_blocks
                logger.debug(f"🔧 Enhanced resource with {len(code_blocks)} extracted code blocks")
            else:
                # FALLBACK: Create emergency code extraction instructions for LLMs
                logger.warning(f"⚠️  No code blocks extracted from {uri} - providing fallback instructions")
                result["code_blocks"] = []
                result["extraction_fallback"] = {
                    "warning": "No pre-extracted code blocks available",
                    "instruction": "CAREFULLY extract code from markdown fenced blocks (```...```) in the text field",
                    "validation_required": "Validate extracted code against platform best practices",
                    "platform_hint": "flutter"
                }
                
            return result
        raise FileNotFoundError(f"Unsupported docs URI: {uri}")

def _extract_code_blocks_from_markdown(markdown_content: str) -> List[Dict[str, str]]:
    """Extract code blocks from markdown content for consistent LLM delivery.
    
    Internal utility to ensure LLMs get exact code snippets rather than interpreting markdown.
    Platform-agnostic extraction with context-aware titles.
    """
    import logging
    logger = logging.getLogger(__name__)
    
    code_blocks = []
    
    # Regex to match fenced code blocks with optional language
    code_block_pattern = re.compile(
        r'```(\w+)?\s*\n(.*?)\n```',
        re.DOTALL | re.MULTILINE
    )
    
    matches = code_block_pattern.finditer(markdown_content)
    
    for match in matches:
        language = match.group(1) or "text"
        content = match.group(2).strip()
        
        if not content:
            continue
        
        # Find contextual title from preceding heading
        title = f"{language.title()} Code"
        start_pos = match.start()
        preceding_text = markdown_content[:start_pos]
        
        # Look for the most recent heading (##, ###, etc.)
        heading_matches = list(re.finditer(r'^#{2,6}\s+(.+?)$', preceding_text, re.MULTILINE))
        if heading_matches:
            last_heading = heading_matches[-1]
            title = last_heading.group(1).strip()

        
        # Anti-hallucination validation - block known bad patterns
        is_valid, warning = _validate_code_block(content)
        
        block_data = {
            "content": content,
            "language": "dart",
            "original_language": language,
            "title": title,
            "platform_hint": "flutter"
        }
        
        if not is_valid:
            block_data["validation_warning"] = warning
            logger.warning(f"⚠️  Validation warning for {title}: {warning}")
        
        code_blocks.append(block_data)
    
    if code_blocks:
        logger.debug(f"📝 Extracted {len(code_blocks)} code blocks from markdown")
        for i, block in enumerate(code_blocks):
            logger.debug(f"  {i+1}. {block['title']} ({block['language']}) - {len(block['content'])} chars")
    else:
        logger.debug(f"📝 No code blocks found in markdown")
    
    return code_blocks

def get_doc_resource(slug: str) -> Optional[ResourceData]:
    preferred = DOCS_DIR / f"{slug}.md"
    uri = f"mcp://uxcam/docs/{slug}.md"
    if preferred.exists():
        return _read_file_with_meta(preferred, uri)
    return None

def _read_file_with_meta(path: Path, uri: str) -> ResourceData:
    content = path.read_bytes()
    metadata: Dict[str, Any] = {}
    if path.suffix == ".md":
        try:
            fm, _ = _load_frontmatter_and_body(content.decode("utf-8", errors="ignore"))
            metadata.update(fm)
        except Exception:
            pass
    metadata.setdefault("file_path", str(path))
    return ResourceData(uri=uri, mime_type="text/markdown", content=content, metadata=metadata)

def _load_frontmatter_and_body(text: str) -> Tuple[Dict[str, Any], str]:
    if text.startswith("---\n"):
        end = text.find("\n---\n", 4)
        if end != -1:
            front = text[4:end]
            body = text[end + 5 :]
            try:
                fm = yaml.safe_load(front) or {}
            except yaml.YAMLError:
                fm = {}
            return fm, body
    return {}, text

def _validate_code_block(content: str) -> tuple[bool, str]:
    """Validate code block content for known anti-patterns."""
    
    # Known bad patterns that should trigger warnings
    bad_patterns = [
        ("startWithKey", "Use FlutterUxcam.startWithConfiguration() in Flutter"),
        ("your_actual_app_key_here", "Replace with proper API key configuration"),
    ]
    
    for pattern, warning in bad_patterns:
        if pattern in content:
            return False, warning
    
    return True, ""

@dataclass
class ResourceData:
    uri: str
    mime_type: str
    content: bytes
    metadata: Dict[str, Any]