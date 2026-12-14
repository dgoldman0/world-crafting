#!/bin/sh
# Run the lab's checks for one commit on a compute machine, in a code folder of that commit's own (lab/README.md,
# "A compute machine").
#
#   lab/tools/check_there.sh <destination> [commit] [name]
#
# <destination> is the machine's folder as send_checkout.sh takes it, host:/path/to/worldlab over SSH or a local
# folder, without spaces: the folder that holds the machine's main copy in checkout/ and its Python environment in
# venv/. [commit] is HEAD by default, and [name], the commit's short hash by default, names the code folder, so a
# branch under work keeps one folder across its commits. The script
#
#   1. sends the commit to <destination>/branches/<name>/ with send_checkout.sh;
#   2. gives that copy the machine's own files where it lacks them, hard-linked from the main copy, so they take no
#      further space: the upstream archives, the tools' inputs and caches, and a copy of lab/local.toml;
#   3. runs `make check` there, detached from the connection, at nice 10, with the environment's Python
#      (CHECK_PYTHON names another) and the temporary folder <destination>/tmp/check-<name>, emptied first, on the
#      machine's drive, since the job wrapper holds a test's run back where the temporary folder's disk is short;
#      the detached runner removes that temporary folder (including read-only test cases) before writing check.exit
#      when `make check` passes, logs an explicit warning to check.log if removal fails while keeping the checks'
#      zero exit status, and leaves the folder in place after a failure for inspection;
#   4. waits for it, prints the end of branches/<name>/check.log and exits with the checks' status.
#
# The checks of two code folders share the machine's store, whose builds go by key, so run one at a time until the
# store locks a build while it compiles. A dropped connection leaves the checks running: check.log and check.exit in
# branches/<name>/ hold the outcome.
set -eu

if [ $# -lt 1 ] || [ $# -gt 3 ]; then
    echo "usage: $0 <destination> [commit] [name]" >&2
    exit 2
fi
destination=${1%/}
commit=${2:-HEAD}

here=$(git -C "$(dirname "$0")" rev-parse --show-toplevel)
sha=$(git -C "$here" rev-parse --verify "$commit^{commit}")
name=${3:-$(git -C "$here" rev-parse --short "$sha")}
case $name in
    ''|.*|*[!A-Za-z0-9._-]*) echo "$0: the name '$name' takes letters, digits, '.', '_' and '-'" >&2; exit 2;;
esac
case $destination in
    *:*) host=${destination%%:*}; root=${destination#*:};;
    *) host=; root=$destination;;
esac
if [ -z "$root" ]; then
    echo "$0: the destination names no folder" >&2
    exit 2
fi
python=${CHECK_PYTHON:-$root/venv/bin/python}
poll=${CHECK_POLL_S:-10}

there() {   # run the script on standard input on the machine, with its arguments
    if [ -n "$host" ]; then ssh "$host" sh -s -- "$@"; else sh -s -- "$@"; fi
}

"$here/lab/tools/send_checkout.sh" "$destination/branches/$name" "$sha"

there "$root" "$name" "$python" <<'EOF'
set -eu
root=$1; name=$2; python=$3
main=$root/checkout; folder=$root/branches/$name; new=$folder/checkout
rm -f "$folder/check.exit"   # the last checks' outcome, so that a start that fails leaves none to be read

own() {   # one of the machine's own folders or files, hard-linked into the new copy where the copy lacks it
    [ -e "$main/$1" ] || return 0
    if [ -d "$main/$1" ]; then
        mkdir -p "$new/$1"
        rsync -a --ignore-existing --link-dest="$main/$1/" "$main/$1/" "$new/$1/"
    elif [ ! -e "$new/$1" ]; then
        mkdir -p "$(dirname "$new/$1")"
        ln "$main/$1" "$new/$1"
    fi
}
own upstream
own python/illumination/sky/data
for path in "$main"/python/atmosphere/*/inputs "$main"/python/atmosphere/*/cache "$main"/python/protection/sources/*; do
    [ -e "$path" ] && own "${path#"$main"/}"
done
if [ -f "$main/lab/local.toml" ] && [ ! -e "$new/lab/local.toml" ]; then
    cp -p "$main/lab/local.toml" "$new/lab/local.toml"
fi

# The last checks' temporary folder goes first. The lab's tests leave cases there that the store has made read-only,
# so the folder is made writable before it is removed.
tmp=$root/tmp/check-$name
if [ -d "$tmp" ]; then
    chmod -R u+w "$tmp"
    rm -rf "$tmp"
fi
mkdir -p "$tmp"
cd "$new"
# setsid's own fork starts the checks in a session without a terminal, which a dropped connection leaves running. A
# job that a shell puts in the background with `&` would ignore SIGINT, and so would every test under it, among them
# the tests that stop a run by that signal.
export TMPDIR="$tmp" LC_ALL=en_US.UTF-8 CHECK_THERE_PYTHON="$python" CHECK_THERE_FOLDER="$folder"
setsid -f sh -c 'nice -n 10 make check PYTHON="$CHECK_THERE_PYTHON" > "$CHECK_THERE_FOLDER/check.log" 2>&1
                 rc=$?
                 if [ "$rc" -eq 0 ] && [ -d "$TMPDIR" ]; then
                     chmod -R u+w "$TMPDIR" >> "$CHECK_THERE_FOLDER/check.log" 2>&1
                     if ! rm -rf "$TMPDIR" >> "$CHECK_THERE_FOLDER/check.log" 2>&1 || [ -e "$TMPDIR" ]; then
                         printf "check_there.sh: warning: checks passed; failed to remove %s\n" "$TMPDIR" >> "$CHECK_THERE_FOLDER/check.log"
                     fi
                 fi
                 printf "%s\n" "$rc" > "$CHECK_THERE_FOLDER/check.exit"' > /dev/null 2>&1 < /dev/null
EOF

there "$root" "$name" "$poll" <<'EOF'
folder=$1/branches/$2
while [ ! -s "$folder/check.exit" ]; do sleep "$3"; done
tail -n 5 "$folder/check.log"
exit "$(cat "$folder/check.exit")"
EOF
