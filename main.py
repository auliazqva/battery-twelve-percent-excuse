"""Battery at 12 Percent: the funniest one-line excuse.

Candidates are drafted in the battery's own voice, each anchored to a
specific drain (brightness, Maps, flashlight, group chat) with the twist
held to the end, then counted against the 140-character gate.
"""

CANDIDATES = [
    "I survived 14 hours of full brightness, Maps, and your ex's group chat — 12% was my resignation letter.",
    "I kept 12% for emergencies — then you used my flashlight to find the charger. Irony killed me.",
    "I held 12% for emergencies, then you opened Maps — so I became the emergency.",
    "You kept the flashlight on to find the charger. I died of irony at 12%.",
    "12%? I spent the other 88% on full brightness, GPS, and 3 a.m. group-chat drama.",
    "I didn't die at 12%; I quit after the flashlight, full brightness, and Maps narrating every turn.",
    "At 12% I chose dignity over watching you film a concert through me at full brightness.",
    "Sorry, 12% is my union limit after Maps, the flashlight, and your group chat's 400 voice notes.",
    "I gave you 88% for brightness, Maps and group-chat chaos; the last 12% is my severance.",
]

# Winner: the emergency-reserve framing explains dying at exactly 12%,
# the flashlight-hunting-the-charger scene is specific, and "irony"
# lands as the final word with no run-up after it.
LINE = (
    "I saved 12% for emergencies — then you used my flashlight "
    "to find the charger. I died of irony."
)


def main() -> None:
    from pathlib import Path

    assert all(1 <= len(c) <= 140 for c in CANDIDATES), "candidate over gate"
    assert LINE.strip(), "line must not be blank"
    assert "\n" not in LINE, "line must be a single line"
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars, gate is 1-140"

    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")  # no trailing newline
    print(f"wrote {len(LINE)} chars to {out}: {LINE}")


if __name__ == "__main__":
    main()
