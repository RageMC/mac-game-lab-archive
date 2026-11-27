#!/bin/bash
# Claude Code MCP server (user scope, every session): freellmpool's free-model tools, with keys from ~/.config/freellm/keys.env.
set -a; [ -f ~/.config/freellm/keys.env ] && . ~/.config/freellm/keys.env; set +a
exec ~/.local/bin/freellmpool mcp
