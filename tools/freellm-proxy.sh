#!/bin/bash
# LaunchAgent local.claude-freellm: freellmpool's OpenAI-compatible proxy on 127.0.0.1:8765 (loopback only, no auth needed).
set -a; [ -f ~/.config/freellm/keys.env ] && . ~/.config/freellm/keys.env; set +a
exec ~/.local/bin/freellmpool proxy --host 127.0.0.1 --port 8765
