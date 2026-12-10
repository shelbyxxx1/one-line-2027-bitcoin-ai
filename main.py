import os
from pathlib import Path


PREDICTION = (
    "65% likely: in 2027, at least three Bitcoin wallet vendors will launch "
    "documented AI-agent spending on mainnet with caps enforced outside the model; "
    "agents get revocable allowances, not seed phrases."
)


def main() -> None:
    output_path = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output") + "/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(
        PREDICTION + "\n", encoding="utf-8", newline="\n"
    )


if __name__ == "__main__":
    main()
