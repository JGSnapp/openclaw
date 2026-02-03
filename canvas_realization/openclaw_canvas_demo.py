#!/usr/bin/env python3
"""OpenClaw canvas wrapper for node devices.

This script provides a Python wrapper over `openclaw nodes canvas` to manage
canvas presentation, navigation, evaluation, snapshots, and A2UI commands.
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


class OpenClawCanvas:
    def __init__(self, cli: str = "openclaw", node: str | None = None) -> None:
        self.cli = cli
        self.node = node

    def _run(self, args: Iterable[str]) -> CommandResult:
        cmd = [self.cli, "nodes", "canvas", *args]
        if self.node:
            cmd.extend(["--node", self.node])
        print(f"\n$ {shlex.join(cmd)}")
        subprocess.run(cmd, check=True)
        return CommandResult(args=list(cmd))

    def present(self, target: str | None = None) -> CommandResult:
        args = ["present"]
        if target:
            args.extend(["--target", target])
        return self._run(args)

    def hide(self) -> CommandResult:
        return self._run(["hide"])

    def navigate(self, url: str) -> CommandResult:
        return self._run(["navigate", url])

    def eval_js(self, javascript: str) -> CommandResult:
        return self._run(["eval", "--js", javascript])

    def snapshot(self, fmt: str = "jpeg", max_width: int | None = None, quality: float | None = None) -> CommandResult:
        args = ["snapshot", "--format", fmt]
        if max_width is not None:
            args.extend(["--max-width", str(max_width)])
        if quality is not None:
            args.extend(["--quality", str(quality)])
        return self._run(args)

    def a2ui_push_text(self, text: str) -> CommandResult:
        return self._run(["a2ui", "push", "--text", text])

    def a2ui_push_jsonl(self, path: str) -> CommandResult:
        return self._run(["a2ui", "push", "--jsonl", path])

    def a2ui_reset(self) -> CommandResult:
        return self._run(["a2ui", "reset"])


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Demo wrapper for OpenClaw canvas commands on nodes.",
    )
    parser.add_argument("--cli", default="openclaw", help="Path to OpenClaw CLI.")
    parser.add_argument("--node", required=True, help="Node id/name/ip to target.")
    parser.add_argument(
        "--target",
        default="http://localhost:18793/__openclaw__/canvas/",
        help="Canvas URL to present or navigate to.",
    )
    return parser


def main() -> None:
    args = build_parser().parse_args()
    canvas = OpenClawCanvas(cli=args.cli, node=args.node)

    canvas.present(target=args.target)
    canvas.snapshot(fmt="jpeg", max_width=900)
    canvas.eval_js("document.title")


if __name__ == "__main__":
    main()
