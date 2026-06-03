#!/usr/bin/env python3
"""Generate a conservative plugin installation strategy."""

from __future__ import annotations

import argparse
import json


PLUGIN_GROUPS = {
    "coding": [
        "github@openai-curated",
        "browser@openai-bundled",
        "chrome@openai-bundled",
        "computer-use@openai-bundled",
        "circleci@openai-curated",
        "sentry@openai-curated",
        "codex-security@openai-curated",
        "figma@openai-curated",
    ],
    "deploy": [
        "vercel@openai-curated",
        "render@openai-curated",
        "netlify@openai-curated",
    ],
    "content": [
        "canva@openai-curated",
        "remotion@openai-curated",
        "shutterstock@openai-curated",
        "fal@openai-curated",
        "latex@openai-bundled",
    ],
    "office": [
        "documents@openai-primary-runtime",
        "spreadsheets@openai-primary-runtime",
        "presentations@openai-primary-runtime",
        "deepnote@openai-curated",
    ],
    "external": [
        "notion@openai-curated",
        "slack@openai-curated",
        "google-drive@openai-curated",
        "google-calendar@openai-curated",
        "gmail@openai-curated",
        "linear@openai-curated",
        "outlook-email@openai-curated",
        "outlook-calendar@openai-curated",
        "sharepoint@openai-curated",
        "teams@openai-curated",
        "asana@openai-curated",
        "zoom@openai-curated",
    ],
    "data_backend": [
        "supabase@openai-curated",
        "neon-postgres@openai-curated",
        "convex@openai-curated",
        "posthog@openai-curated",
        "datadog@openai-curated",
    ],
}

KNOWN_ON_DEMAND = {
    "cloudflare@openai-curated": "May add cloudflare-api MCP; install only when ready to authorize.",
    "heygen@openai-curated": "Observed skill description length issue in current Codex build.",
    "build-web-data-visualization@openai-curated": "Observed bundled skill name length issue in current Codex build.",
}


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--profile", choices=["minimal", "balanced", "full"], default="balanced")
    args = parser.parse_args()

    if args.profile == "minimal":
        groups = ["coding", "office"]
    elif args.profile == "balanced":
        groups = ["coding", "deploy", "content", "office", "external"]
    else:
        groups = list(PLUGIN_GROUPS)

    install_now = []
    for group in groups:
        install_now.extend(PLUGIN_GROUPS[group])

    result = {
        "profile": args.profile,
        "install_now": sorted(set(install_now)),
        "install_on_demand": KNOWN_ON_DEMAND,
        "notes": [
            "Installing a plugin is not the same as authorizing private data access.",
            "Run codex doctor --summary after installation.",
            "If startup shows invalid skill or auth required errors, remove the plugin and mark it on-demand.",
        ],
    }
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
