#!/bin/bash
# Make a practice project, corner-shop, in your project folder.
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd)
list="$HOME/.config/agentic-mac/projects"
root="$HOME/Projects"
if [ -r "$list" ]; then root=$(cat "$list"); fi
demo="$root/corner-shop"

if [ -e "$demo" ]; then
  echo "$demo exists already. Move it away to start again."
  exit 1
fi
mkdir -p "$root"
if [ -z "$(git -C "$root" config user.email || true)" ]; then
  echo 'Git does not know you yet. Run: git config --global user.name "..." and git config --global user.email "..."'
  exit 1
fi
cp -R "$here/corner-shop" "$demo"
git -C "$demo" init -q -b main
git -C "$demo" add -A
git -C "$demo" commit -q -m "Start of the corner shop"
echo "Made $demo. Open it with Hyper O, then type: corner"
