"""BTC Tomorrow: Sharpest Price Call Wins.

Writes a one-sentence BTC call for tomorrow (9 Dec 2026) to
$MAKEFUN_OUTPUT_DIR/entry.txt. Pure standard library, no network.
"""
import os

CALL = (
    "Tomorrow BTC pushes to $49,000 as the Fed's rate decision lands, "
    "with the post-quantum backing from BlackRock and Coinbase keeping "
    "dip buyers active; the call dies if BTC closes the day below $45,800."
)


def main():
    # Gate self-check: entry must be 1-400 chars of non-blank UTF-8 text.
    assert 1 <= len(CALL) <= 400, "call outside the 1-400 char gate"
    assert CALL.strip(), "call is blank"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(CALL)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
