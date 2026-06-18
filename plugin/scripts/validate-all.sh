#!/usr/bin/env bash
# scripts/validate-all.sh -- compatibility shim.
# The real validator is validate-skills.py (open-spec conformance + self-containment).
# Kept so existing CI/docs references to validate-all.sh keep working.
exec python3 "$(dirname "$0")/validate-skills.py" "$@"
