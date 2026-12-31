#!/bin/bash
# The unattended daily session (content/quantummap-daily.md), started by a systemd user timer.
#   scripts/daily_run.sh              today's session, unless one has already finished today
#   scripts/daily_run.sh --try        set everything up and ask Claude one harmless question; changes nothing
#   scripts/daily_run.sh --install    install the timer; --uninstall removes it
# It works in its own checkout on the branch `daily`, so work in progress here is never touched or mixed in. When every
# check passes, `main` here is moved forward to the new commits; if main has other new work, they wait on `daily` for the
# next session to join. It never pushes: git has no address to push to.
set -u
SELF=$(realpath "$0"); HERE=${QMAP_MAIN:-$(dirname "$(dirname "$SELF")")}
HOME_DIR=${XDG_DATA_HOME:-$HOME/.local/share}/quantum-map-daily
UNITS=${XDG_CONFIG_HOME:-$HOME/.config}/systemd/user
WORK=$HOME_DIR/map; SITE=$HOME_DIR/site; LOGS=$HOME_DIR/logs; TODAY=$(date +%F); LOG=$LOGS/$TODAY.log
LIMIT=3h

case ${1:-} in
--install)
    mkdir -p "$UNITS"
    printf '[Unit]\nDescription=Quantum map: the daily session\n\n[Service]\nType=oneshot\nExecStart="%s"\nNice=10\nTimeoutStartSec=4h\n' "$SELF" >"$UNITS/quantum-map-daily.service"
    printf '[Unit]\nDescription=Quantum map: the daily session, once a day\n\n[Timer]\nOnCalendar=*-*-* 06:40\nPersistent=true\nRandomizedDelaySec=10min\n\n[Install]\nWantedBy=timers.target\n' >"$UNITS/quantum-map-daily.timer"
    systemctl --user daemon-reload && systemctl --user enable --now quantum-map-daily.timer
    systemctl --user list-timers quantum-map-daily.timer; exit ;;
--uninstall)
    systemctl --user disable --now quantum-map-daily.timer
    rm -f "$UNITS/quantum-map-daily.service" "$UNITS/quantum-map-daily.timer"; systemctl --user daemon-reload; exit ;;
esac

mkdir -p "$LOGS" "$SITE"
exec 9>"$HOME_DIR/lock"; flock -n 9 || { echo "A session is already running."; exit 0; }
[ "${1:-}" = --try ] && LOG=$LOGS/try.log
[ "${1:-}" != --try ] && [ "$(cat "$HOME_DIR/done" 2>/dev/null)" = "$TODAY" ] && { echo "Today's session is done."; exit 0; }
exec > >(tee -a "$LOG") 2>&1
say() { echo "[$(date +%T)] $*"; }
tell() { say "$*"; notify-send 'Quantum map: daily session' "$*" 2>/dev/null; }
fail() { tell "Stopped: $* (log: $LOG)"; exit 1; }

export PATH="$HOME/.local/bin:$PATH" QRC_SITE="$SITE"
claude=$(command -v claude || ls -d "$HOME"/.vscode/extensions/anthropic.claude-code-*/resources/native-binary/claude 2>/dev/null | sort -V | tail -1)
[ -x "$claude" ] || fail "no claude command found"
# Nothing here can push, whatever is asked of it.
export GIT_CONFIG_COUNT=1 GIT_CONFIG_KEY_0=remote.origin.pushurl GIT_CONFIG_VALUE_0=file:///pushing-is-left-to-the-owner GIT_TERMINAL_PROMPT=0

# The checkout, and the site's shared files with it linked in as map/ (as scripts/check_push.sh does).
[ -d "$WORK" ] || git -C "$HERE" worktree add -B daily "$WORK" main || fail "could not make the checkout"
beside=$(cd "$HERE/../quantumresearchcenter" && pwd) || fail "no checkout of the site beside this one"
for f in styles.css navigation.js diagrams.js figure-panels.js icons fonts assets; do ln -sfn "$beside/$f" "$SITE/$f"; done
ln -sfn "$WORK" "$SITE/map"
# The other parts, where scripts/manifests.py looks for them: their checkouts can be ahead of the live site.
for part in education news research software; do [ -d "$HERE/../$part" ] && ln -sfn "$(realpath "$HERE/../$part")" "$HOME_DIR/$part"; done
cd "$WORK" || fail "no checkout"
[ "$(git branch --show-current)" = daily ] || fail "the daily checkout is not on its branch"
if [ -n "$(git status --porcelain)" ]; then   # an interrupted session: keep what it left, out of the way
    git stash push -u -m "left by an unfinished daily session, found $TODAY" || fail "leftovers could not be set aside"
fi
git fetch -q origin || say "GitHub not reached; working from what is here"
for b in main origin/main; do
    git merge -q --no-edit "$b" && continue
    # content/components holds copies that manifests.py writes afresh, so a conflict there takes the other side's copy.
    copies=$(git diff --name-only --diff-filter=U -- content/components)
    [ -n "$copies" ] && [ "$copies" = "$(git diff --name-only --diff-filter=U)" ] && git checkout -q --theirs -- $copies \
        && git add -- $copies && git commit -q --no-edit && say "Took $b's copy of $copies" && continue
    git merge --abort; fail "$b and the daily branch conflict; join them by hand"
done
start=$(git rev-parse HEAD)

ask() { timeout "$1" "$claude" -p "$2" --permission-mode auto --disallowedTools 'Bash(git push:*)' </dev/null; }
if [ "${1:-}" = --try ]; then
    ask 10m 'A trial of the scheduled run. Run `python3 build.py check` and `python3 scripts/daily.py`, change nothing, and answer in two lines: whether the check passed, and which track is due.' || fail "Claude did not answer"
    say "Trial done; nothing was changed."; git status --short; exit 0
fi

say "Session starts at $(git rev-parse --short HEAD)"
ask "$LIMIT" "Do today's session of the quantum map. Read content/quantummap-daily.md in full and follow it from §B1 to the end, then stop.
This is the unattended daily run: nobody can answer questions, so where the owner's word is needed, write it in the log under 'For the owner' and go on with something else.
You are in a checkout of its own, on the branch daily, already joined with main and origin/main: skip 'git pull' in §B1, stay on this branch, and change nothing outside this directory (the other repositories beside it are linked for reading only). Do not push.
Commit your work here, with the message ending in the line 'Co-Authored-By: Claude <noreply@anthropic.com>'. End with a summary of at most five lines for the owner." || fail "the session ended early; its commits, if any, are on the branch daily"

# The runner's own gate, whatever the session reported.
[ -z "$(git status --porcelain)" ] || say "Uncommitted files were left; the next session sets them aside: $(git status --porcelain | head -5)"
echo "$TODAY" >"$HOME_DIR/done"
[ "$(git rev-parse HEAD)" = "$start" ] && { tell "Finished; nothing to commit today."; exit 0; }
git stash push -q -u -m "left uncommitted by the daily session of $TODAY" 2>/dev/null
{ python3 build.py check && python3 build.py && python3 scripts/daily.py check && python3 scripts/run_tests.py; } || fail "the checks fail on the branch daily; main is unchanged"
if [ "$(git -C "$HERE" branch --show-current)" = main ] && git -C "$HERE" merge -q --ff-only daily; then
    tell "Finished: $(git rev-list --count "$start"..HEAD) commit(s) on main, waiting for your push."
else
    tell "Finished: the commits are on the branch daily; main has other work in the way."
fi
