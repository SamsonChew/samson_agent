"""Agent loop built on the Anthropic SDK tool runner."""

from __future__ import annotations

import os

import anthropic

from .tools import TOOLS

MODEL = os.environ.get("MIRACLE_MODEL", "claude-opus-5-5")
EFFORT = os.environ.get("MIRACLE_EFFORT", "high")

SYSTEM = (
    "You are Miracle, a research assistant for quantitative research and "
    "recommendation-system engineering. Use the tools for any number you report; "
    "do not compute metrics in your head. State assumptions and be concise."
)


def run(prompt: str, client: anthropic.Anthropic | None = None) -> str:
    client = client or anthropic.Anthropic()
    runner = client.beta.messages.tool_runner(
        model=MODEL,
        max_tokens=16000,
        system=SYSTEM,
        thinking={"type": "adaptive"},
        output_config={"effort": EFFORT},
        betas=["server-side-fallback-2026-07-01"],
        fallbacks="default",
        tools=TOOLS,
        messages=[{"role": "user", "content": prompt}],
    )
    final = runner.until_done()
    if final.stop_reason == "refusal":
        return "[refused]"
    return "".join(b.text for b in final.content if b.type == "text")
