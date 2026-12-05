import os
from pathlib import Path

# The line pairs a verifiable on-chain count with an open correction record.
TAGLINE = "Nightshift counts the real x402 agent-payments economy on-chain. Corrections stay public."


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TAGLINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
