#!/usr/bin/env python3
"""Codex OAuth login + model usage via OpenClaw CLI.

This script wraps the OpenClaw CLI commands to:
1) Run the Codex OAuth login flow.
2) Run a sample agent message using the Codex model.

It does not store secrets itself; OpenClaw stores OAuth tokens in its auth profiles.
"""

from __future__ import annotations

import argparse
import shlex
import subprocess
from dataclasses import dataclass
from typing import Iterable


@dataclass(frozen=True)
class CommandResult:
    args: list[str]


class OpenClawCodexOAuth:
    def __init__(self, cli: str = "openclaw") -> None:
        self.cli = cli

    def _run(self, args: Iterable[str]) -> CommandResult:
        cmd = [self.cli, *args]
        print(f"\n$ {shlex.join(cmd)}")
        subprocess.run(cmd, check=True)
        return CommandResult(args=list(cmd))

    def login_codex_oauth(self) -> CommandResult:
        """Run the Codex OAuth flow in the terminal."""
        return self._run(["models", "auth", "login", "--provider", "openai-codex"])

    def send_agent_message(self, message: str, model: str) -> CommandResult:
        """Send a single agent message using the Codex model."""
        return self._run(["agent", "--message", message, "--model", model])


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Run Codex OAuth login and then call the Codex model via OpenClaw.",
    )
    parser.add_argument(
        "--cli",
        default="openclaw",
        help="Path to the OpenClaw CLI binary.",
    )
    parser.add_argument(
        "--model",
        default="openai-codex/gpt-5.2",
        help="Codex model ID to use for the example run.",
    )
    parser.add_argument(
        "--message",
        default="Напиши краткое резюме репозитория.",
        help="Message to send to the agent after login.",
    )
    parser.add_argument(
        "--skip-login",
        action="store_true",
        help="Skip the OAuth login step (use if already authenticated).",
    )
    return parser


def main() -> None:
    args = build_parser().parse_args()
    client = OpenClawCodexOAuth(cli=args.cli)

    if not args.skip_login:
        client.login_codex_oauth()

    client.send_agent_message(message=args.message, model=args.model)


if __name__ == "__main__":
    main()
