#!/usr/bin/env python3
"""OpenClaw managed browser profile wrapper (openclaw-managed).

This script provides a Python wrapper over the OpenClaw CLI for the managed
browser profile ("openclaw"). It covers the most commonly used commands and
exposes a raw runner to reach the full CLI surface.
"""

from __future__ import annotations

import argparse
import shlex
import subprocess
from dataclasses import dataclass
from typing import Iterable, Sequence


@dataclass(frozen=True)
class CommandResult:
    args: list[str]


class OpenClawBrowser:
    def __init__(self, cli: str = "openclaw", profile: str = "openclaw") -> None:
        self.cli = cli
        self.profile = profile

    def _run(self, args: Iterable[str]) -> CommandResult:
        cmd = [self.cli, "browser", "--browser-profile", self.profile, *args]
        print(f"\n$ {shlex.join(cmd)}")
        subprocess.run(cmd, check=True)
        return CommandResult(args=list(cmd))

    def run_raw(self, args: Sequence[str]) -> CommandResult:
        """Run any browser subcommand verbatim (full CLI surface)."""
        return self._run(args)

    def status(self) -> CommandResult:
        return self._run(["status"])

    def start(self) -> CommandResult:
        return self._run(["start"])

    def stop(self) -> CommandResult:
        return self._run(["stop"])

    def open_url(self, url: str) -> CommandResult:
        return self._run(["open", url])

    def navigate(self, url: str) -> CommandResult:
        return self._run(["navigate", url])

    def snapshot(self, mode: str | None = None) -> CommandResult:
        args = ["snapshot"]
        if mode:
            args.extend(["--format", mode])
        return self._run(args)

    def screenshot(self, full_page: bool = False) -> CommandResult:
        args = ["screenshot"]
        if full_page:
            args.append("--full-page")
        return self._run(args)

    def click(self, ref: str, double: bool = False) -> CommandResult:
        args = ["click", ref]
        if double:
            args.append("--double")
        return self._run(args)

    def type_text(self, ref: str, text: str, submit: bool = False) -> CommandResult:
        args = ["type", ref, text]
        if submit:
            args.append("--submit")
        return self._run(args)

    def press(self, key: str) -> CommandResult:
        return self._run(["press", key])

    def hover(self, ref: str) -> CommandResult:
        return self._run(["hover", ref])

    def scroll_into_view(self, ref: str) -> CommandResult:
        return self._run(["scrollintoview", ref])

    def select(self, ref: str, *options: str) -> CommandResult:
        return self._run(["select", ref, *options])

    def drag(self, source_ref: str, target_ref: str) -> CommandResult:
        return self._run(["drag", source_ref, target_ref])

    def wait_text(self, text: str) -> CommandResult:
        return self._run(["wait", "--text", text])

    def wait_url(self, pattern: str) -> CommandResult:
        return self._run(["wait", "--url", pattern])

    def wait_fn(self, javascript: str) -> CommandResult:
        return self._run(["wait", "--fn", javascript])

    def console(self, level: str | None = None) -> CommandResult:
        args = ["console"]
        if level:
            args.extend(["--level", level])
        return self._run(args)

    def errors(self, clear: bool = False) -> CommandResult:
        args = ["errors"]
        if clear:
            args.append("--clear")
        return self._run(args)

    def requests(self, pattern: str | None = None, clear: bool = False) -> CommandResult:
        args = ["requests"]
        if pattern:
            args.extend(["--filter", pattern])
        if clear:
            args.append("--clear")
        return self._run(args)

    def cookies(self) -> CommandResult:
        return self._run(["cookies"])

    def cookies_set(self, name: str, value: str, url: str) -> CommandResult:
        return self._run(["cookies", "set", name, value, "--url", url])

    def cookies_clear(self) -> CommandResult:
        return self._run(["cookies", "clear"])

    def storage_local_get(self) -> CommandResult:
        return self._run(["storage", "local", "get"])

    def storage_local_set(self, key: str, value: str) -> CommandResult:
        return self._run(["storage", "local", "set", key, value])

    def storage_session_clear(self) -> CommandResult:
        return self._run(["storage", "session", "clear"])

    def set_offline(self, enabled: bool) -> CommandResult:
        return self._run(["set", "offline", "on" if enabled else "off"])

    def set_headers_json(self, json_payload: str) -> CommandResult:
        return self._run(["set", "headers", "--json", json_payload])

    def set_credentials(self, username: str | None = None, password: str | None = None) -> CommandResult:
        if username is None or password is None:
            return self._run(["set", "credentials", "--clear"])
        return self._run(["set", "credentials", username, password])

    def set_geo(self, lat: float | None = None, lon: float | None = None, origin: str | None = None) -> CommandResult:
        if lat is None or lon is None:
            return self._run(["set", "geo", "--clear"])
        args = ["set", "geo", str(lat), str(lon)]
        if origin:
            args.extend(["--origin", origin])
        return self._run(args)

    def set_media(self, mode: str) -> CommandResult:
        return self._run(["set", "media", mode])

    def set_timezone(self, tz: str) -> CommandResult:
        return self._run(["set", "timezone", tz])

    def set_locale(self, locale: str) -> CommandResult:
        return self._run(["set", "locale", locale])

    def set_device(self, device: str) -> CommandResult:
        return self._run(["set", "device", device])


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Demo wrapper for OpenClaw managed browser profile.",
    )
    parser.add_argument("--cli", default="openclaw", help="Path to OpenClaw CLI.")
    parser.add_argument("--profile", default="openclaw", help="Browser profile name.")
    parser.add_argument("--url", default="https://example.com", help="URL to open.")
    return parser


def main() -> None:
    args = build_parser().parse_args()
    browser = OpenClawBrowser(cli=args.cli, profile=args.profile)

    browser.status()
    browser.start()
    browser.open_url(args.url)
    browser.snapshot()
    browser.screenshot(full_page=True)


if __name__ == "__main__":
    main()
