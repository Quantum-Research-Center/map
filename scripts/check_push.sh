#!/bin/sh
# What GitHub runs before it publishes the map (.github/workflows/pages.yml), run before a push leaves this machine.
# It checks the commit being pushed, in a clean temporary copy, so uncommitted files and old built pages cannot hide a
# problem. Like the workflow, it reads the site's frame and the other parts' manifests from the live site, so it needs
# the network; the site's shared files come from the checkout beside this one, or QRC_SITE.
# Install it once as the pre-push hook:
#   ln -s ../../scripts/check_push.sh .git/hooks/pre-push
# Run it by hand with `sh scripts/check_push.sh`, which checks the last commit; skip it once with `git push --no-verify`.
set -e
cd "$(git rev-parse --show-toplevel)"

# As a hook, git lists what is pushed on stdin: <local ref> <local commit> <remote ref> <remote commit>.
# Only main is published. By hand (no remote name in $1), check the last commit.
if [ -n "$1" ]; then
    commit=
    while read -r _ local remote _; do
        case $remote in refs/heads/main) commit=$local ;; esac
    done
    case $commit in *[!0]*) ;; *) exit 0 ;; esac  # main is not pushed, or is being deleted
else
    commit=$(git rev-parse HEAD)
fi

# A commit whose files already passed is not checked again when a push is retried.
stamp="$(git rev-parse --absolute-git-dir)/check_push.passed"
tree=$(git rev-parse "$commit^{tree}")
if [ "$(cat "$stamp" 2>/dev/null)" = "$tree" ]; then
    echo "Already checked: these files passed every check."
    exit 0
fi

site=$(cd "${QRC_SITE:-../quantumresearchcenter}" && pwd) || { echo "No checkout of the site; set QRC_SITE."; exit 1; }
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
trap 'exit 1' HUP INT TERM
mkdir "$work/map" "$work/site"
git archive -o "$work/commit.tar" "$commit"
tar -xf "$work/commit.tar" -C "$work/map"
# The site's shared files with the copy linked in as map/, as the site serves them.
for shared in styles.css navigation.js diagrams.js figure-panels.js icons fonts assets; do
    ln -s "$site/$shared" "$work/site/$shared"
done
ln -s "$work/map" "$work/site/map"

QRC_SITE=$work/site
QRC_SHELL=https://quantumresearch.center/assets/shell.json
export QRC_SITE QRC_SHELL
# git gives a hook its own variables; the tests must not act on this repository through them.
unset GIT_DIR GIT_WORK_TREE GIT_INDEX_FILE
cd "$work/map"

step() {
    printf '%s ... ' "$1"
    shift
    if "$@" >"$work/log" 2>&1; then
        echo ok
    else
        echo FAILED
        tail -n 60 "$work/log"
        echo "Nothing was pushed. Fix this, commit, and push again."
        exit 1
    fi
}

echo "Checking the map before the push (about a minute and a half)"
python3 scripts/manifests.py >"$work/log" 2>&1 || cat "$work/log"  # an unreachable manifest keeps its committed copy
step "Check the map's data" python3 build.py check
step "Build the map" python3 build.py
step "Tests" python3 scripts/run_tests.py

echo "$tree" >"$stamp"
