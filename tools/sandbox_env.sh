#!/usr/bin/env bash
# Agent sandbox environment for BACF (idempotent). Humans keep their normal local setup.
#
#   source tools/sandbox_env.sh            # from the repo root, then e.g.:
#   python publish/build_bundle.py --check
#
# Installs the dependencies into the git-ignored folder .sandbox/ (not globally), only if missing.
# New dependencies go into PACKAGES / CHECK, not into ad hoc installs.

REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
SANDBOX="$REPO/.sandbox"
PACKAGES="rdflib pyshifty pytest"        # add pylode only when the site has to be built locally
CHECK="import rdflib, shifty, pytest"

export PYTHONPATH="$SANDBOX/site:$REPO/python/src${PYTHONPATH:+:$PYTHONPATH}"
export PYTHONDONTWRITEBYTECODE=1
export PIP_CACHE_DIR="${TMPDIR:-/tmp}/bacf-pip-cache"

if ! python3 -c "$CHECK" 2>/dev/null; then
    echo "installing $PACKAGES into $SANDBOX/site ..."
    python3 -m pip install --quiet --disable-pip-version-check --target "$SANDBOX/site" $PACKAGES \
        && rm -rf "$PIP_CACHE_DIR"
fi

if python3 -c "$CHECK" 2>/dev/null; then
    echo "ready"
else
    echo "WARNING: BACF sandbox environment incomplete (pip install failed?)"
fi
