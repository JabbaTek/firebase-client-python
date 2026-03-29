from __future__ import annotations

import argparse
import json
from typing import Any

from .client import FirebaseRestClient
from .config import load_config


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Firebase Realtime Database REST API client"
    )
    parser.add_argument(
        "method",
        choices=["get", "post", "put", "patch", "delete"],
        help="HTTP-style Firebase database operation",
    )
    parser.add_argument("path", help="Firebase database path without the .json suffix")
    parser.add_argument(
        "payload",
        nargs="?",
        help="JSON payload for post/put/patch requests",
    )
    parser.add_argument(
        "--config",
        default="config.json",
        help="Path to the JSON config file",
    )
    return parser.parse_args()


def load_payload(raw_payload: str | None) -> Any:
    if raw_payload is None:
        return None

    try:
        return json.loads(raw_payload)
    except json.JSONDecodeError as exc:
        raise SystemExit(f"Invalid JSON payload: {exc}") from exc


def main() -> None:
    args = parse_args()
    config = load_config(args.config)
    client = FirebaseRestClient(config)
    payload = load_payload(args.payload)

    operation = getattr(client, args.method)
    result = operation(args.path, payload) if args.method in {"post", "put", "patch"} else operation(args.path)

    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
