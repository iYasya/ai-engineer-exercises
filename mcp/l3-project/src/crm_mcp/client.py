"""Your own MCP client: the bridge between an MCP server and the Anthropic Messages API."""

from __future__ import annotations

from anthropic import AsyncAnthropic
from anthropic.types import ToolParam, ToolResultBlockParam
from mcp import Client
from mcp.types import CallToolResult, Tool

from crm_mcp.config import CLIENT_MODEL


def to_anthropic_tools(tools: list[Tool]) -> list[ToolParam]:
    """Convert MCP tool definitions to Messages API tool definitions.

    Map `name`, `description` and `input_schema` (the wire's `inputSchema`; `mcp_types` models
    use snake_case attributes) -> `input_schema`. Keep the order the server returned (it is
    deterministic, which helps prompt caching). Do not forward `output_schema`.
    """
    raise NotImplementedError


def to_tool_result(tool_use_id: str, result: CallToolResult) -> ToolResultBlockParam:
    """Convert a `CallToolResult` to a `tool_result` block.

    Text/structured content becomes the block content; `result.is_error` becomes `is_error=True`
    so the model sees the failure and can react.
    """
    raise NotImplementedError


async def run_conversation(
    llm: AsyncAnthropic,
    mcp: Client,
    user_message: str,
    *,
    model: str = CLIENT_MODEL,
    max_turns: int = 8,
) -> str:
    """Tool-use loop: list the server's tools, send them to the model, execute each `tool_use`
    through `mcp.call_tool`, feed the results back, and return the final text. `model` defaults to
    `CLIENT_MODEL` from `config.py`.

    A protocol error raised by `mcp.call_tool` (`MCPError`) is also fed back as an error result
    rather than crashing the loop. Raises `RuntimeError` after `max_turns` model calls.
    """
    raise NotImplementedError
