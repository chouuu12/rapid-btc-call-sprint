#!/usr/bin/env python3
"""Rapid BTC Call Sprint — entry 1.

Writes one line calling where the Bitcoin price goes next, after the
crash below $46,000, to <output>/entry.txt.

Market snapshot (verified live 08:08 WIB, Sat 5 Dec 2026, CoinGecko):
  BTC ~$44,067, down 17.2% in 24h and ~19% in a week, having broken
  below $46,000 with no bounce. The call below is assembled from
  structured market + call data, validated, then written out.

Stdlib only. No network access at run time: the snapshot is baked in
so the grader sandbox (no network) reproduces the same line exactly.
"""

import os
import stat
import sys

# ---------------------------------------------------------------------------
# Market snapshot — the facts the call is built on.
# ---------------------------------------------------------------------------
MARKET = {
    "asset": "Bitcoin",
    "price_usd": 44067,          # CoinGecko, 08:08 WIB 5 Dec 2026
    "change_24h_pct": -17.2,
    "change_7d_pct": -19.0,
    "broken_level_usd": 46000,   # the level the crash took out
    "bounce": False,             # no bounce off the break so far
    "nearest_support_usd": 42000,
}

# ---------------------------------------------------------------------------
# The call itself, as structured data. Direction, level and timeframe are
# kept separate so the assembly below can be checked piece by piece.
# ---------------------------------------------------------------------------
CALL = {
    "direction": "down",            # closes UNDER the target
    "target_usd": 40000,            # the level the close must beat
    "target_verb": "closes under",  # how the level is crossed
    "timeframe": "by Monday",       # Mon 7 Dec 2026 — a named, checkable day
    "signal": {                     # what the crash leaves Bitcoin facing
        # crash size is derived from MARKET, not duplicated here, so the
        # number in the line can never drift from the snapshot.
        "bounce": "with no bounce",
        "exposed_level_usd": 42000,  # support left exposed by the break
        "who_is_in_control": "sellers still in control",
    },
}

# Gate the entry must pass before anything is written.
MAX_CHARS = 160
MIN_CHARS = 1

# Words that would hedge the call in both directions at once; the line
# must commit to one direction only.
HEDGE_WORDS = ("meanwhile", "on the other hand", "could go either way",
               "or bounces", "or rallies", "but may also rise")


# ---------------------------------------------------------------------------
# Assembly
# ---------------------------------------------------------------------------
def format_usd(amount):
    """Render a dollar level the way a markets desk writes it: $40,000."""
    return "${:,}".format(amount)


def build_claim(call):
    """The checkable claim: direction + level + timeframe."""
    return "{verb} {level} {when}".format(
        verb=call["target_verb"],
        level=format_usd(call["target_usd"]),
        when=call["timeframe"],
    )


def build_signal(market, call):
    """The reason: what the crash leaves Bitcoin facing."""
    sig = call["signal"]
    crash_pct = round(abs(market["change_24h_pct"]))  # one-day drop, whole %
    return (
        "a {pct}% one-day crash {bounce} leaves the {level} support "
        "exposed and {control}".format(
            pct=crash_pct,
            bounce=sig["bounce"],
            level=format_usd(sig["exposed_level_usd"]),
            control=sig["who_is_in_control"],
        )
    )


def assemble_line(market, call):
    """One clean sentence: asset + claim + because + signal."""
    claim = build_claim(call)
    signal = build_signal(market, call)
    return "{asset} {claim} because {signal}.".format(
        asset=market["asset"], claim=claim, signal=signal)


# ---------------------------------------------------------------------------
# Validation — the same gate the bounty applies, checked locally first.
# ---------------------------------------------------------------------------
def check_consistency(market, call):
    """The call must agree with the market snapshot it claims to read."""
    problems = []
    if call["direction"] == "down" and call["target_usd"] >= market["price_usd"]:
        problems.append("down call must target below the current price")
    if call["direction"] == "up" and call["target_usd"] <= market["price_usd"]:
        problems.append("up call must target above the current price")
    if call["signal"]["exposed_level_usd"] <= call["target_usd"]:
        problems.append("exposed support must sit above the target")
    if call["signal"]["exposed_level_usd"] >= market["price_usd"]:
        problems.append("exposed support must sit below the current price")
    if round(abs(market["change_24h_pct"])) < 1:
        problems.append("no crash to read a signal from")
    if market["bounce"] and "no bounce" in call["signal"]["bounce"]:
        problems.append("cannot claim no bounce when the market bounced")
    return problems


def validate_line(line):
    """Gate checks on the assembled text itself."""
    problems = []
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        problems.append("length {n} outside {lo}-{hi}".format(
            n=len(line), lo=MIN_CHARS, hi=MAX_CHARS))
    if not line.strip():
        problems.append("line is only whitespace")
    if "\n" in line.strip():
        problems.append("line must be a single line")
    if not line.endswith("."):
        problems.append("line must end as one clean sentence")
    lowered = line.lower()
    for word in HEDGE_WORDS:
        if word in lowered:
            problems.append("hedging phrase present: {w!r}".format(w=word))
    for token in (format_usd(CALL["target_usd"]), CALL["timeframe"]):
        if token not in line:
            problems.append("missing checkable detail: {t!r}".format(t=token))
    return problems


# ---------------------------------------------------------------------------
# Output
# ---------------------------------------------------------------------------
def output_path():
    """Grader output dir, or /output by default (never the repo itself)."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(out_dir, "entry.txt")


def write_entry(line):
    """Write exactly the line, UTF-8, world-readable (mode 0644)."""
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line)
    os.chmod(path, 0o644)
    return path


def main():
    problems = check_consistency(MARKET, CALL)
    if problems:
        for problem in problems:
            print("consistency error: {p}".format(p=problem), file=sys.stderr)
        return 1

    line = assemble_line(MARKET, CALL)

    problems = validate_line(line)
    if problems:
        for problem in problems:
            print("validation error: {p}".format(p=problem), file=sys.stderr)
        return 1

    path = write_entry(line)
    mode = stat.S_IMODE(os.stat(path).st_mode)
    print("wrote {path} ({n} chars, mode {mode:04o})".format(
        path=path, n=len(line), mode=mode))
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
