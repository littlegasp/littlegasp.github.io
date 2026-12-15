#!/bin/sh
# One-time setup for the reel and image tools in a fresh machine/sandbox (recreated 15 Dec 2026).
# The older scripts expect these files under /tmp/claude-0, so this copies them there.
set -e
HERE=$(cd "$(dirname "$0")" && pwd)
mkdir -p /tmp/claude-0/fonts /tmp/claude-0/reelhost /tmp/claude-0/newreels
cd /tmp/claude-0/fonts && npm i -s @fontsource/caprasimo @fontsource/figtree @fontsource/cormorant-garamond @fontsource/caveat @fontsource/dm-serif-display @fontsource/kalam @fontsource/nanum-pen-script @fontsource/rozha-one
cp "$HERE/vtime.js" "$HERE/fontroute.py" "$HERE/flow-auto.py" /tmp/claude-0/
cp "$HERE/host.html" /tmp/claude-0/reelhost/
echo "Now serve the repo on :8765 (python3 -m http.server 8765 from the repo root) and /tmp/claude-0/reelhost on :8766."
