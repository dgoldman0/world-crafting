#!/bin/sh
# Send the lab's code at one commit to a machine that holds no version control (lab/README.md, "A compute machine").
#
#   lab/tools/send_checkout.sh <destination> [commit]
#
# <destination> is the folder that holds the machine's copy, as rsync names it: host:/path/to/worldlab over SSH, or a
# local folder. [commit] is HEAD by default. The script exports the commit's tracked files with git archive and
# makes <destination>/checkout equal to them, so a file an earlier commit held and this one dropped goes too. What
# Git ignores stays as the machine has it: its upstream archives, its lab/local.toml, the tools' inputs and caches
# and Python's own. <destination>/checkout.json then names the commit and the time it was sent.
set -eu

if [ $# -lt 1 ] || [ $# -gt 2 ]; then
    echo "usage: $0 <destination> [commit]" >&2
    exit 2
fi
destination=${1%/}
commit=${2:-HEAD}

root=$(git -C "$(dirname "$0")" rev-parse --show-toplevel)
sha=$(git -C "$root" rev-parse --verify "$commit^{commit}")

work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
mkdir "$work/checkout"
git -C "$root" archive --format=tar "$sha" | tar -x -C "$work/checkout"
printf '{\n "commit": "%s",\n "sent": "%s"\n}\n' "$sha" "$(date -u +%Y-%m-%dT%H:%M:%SZ)" > "$work/checkout.json"

# The receiver's files that Git ignores are protected from --delete; the rules follow .gitignore. --mkpath
# (rsync 3.2.3 and later) makes the destination's folders where they are missing, and --checksum compares the files'
# bytes, since git archive gives every file its commit's time and two commits may share a second.
rsync -a --checksum --delete --mkpath \
    --filter='P /upstream/***' \
    --filter='P /build/***' \
    --filter='P /lab/local.toml' \
    --filter='P /python/atmosphere/*/inputs/***' \
    --filter='P /python/atmosphere/*/cache/***' \
    --filter='P /python/protection/sources/*' \
    --filter='P /python/illumination/sky/data/***' \
    --filter='P /python/illumination/sky/work/***' \
    --filter='P /paper/sources/originals/***' \
    --filter='P /paper/build/***' \
    --filter='P __pycache__/***' \
    --filter='P .pytest_cache/***' \
    "$work/checkout/" "$destination/checkout/"
rsync -a --checksum "$work/checkout.json" "$destination/checkout.json"
echo "sent $sha to $destination/checkout"
