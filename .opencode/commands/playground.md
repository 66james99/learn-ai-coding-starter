---
description: Start the playground server on a port and show current TCP listeners
---

Start the project playground server with `uv run playground/server.py $ARGUMENTS`. If no port was given, use the default port 8080.

Here are the TCP ports currently listening:

!`lsof -nP -iTCP -sTCP:LISTEN`
