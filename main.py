"""Sauvage-inspired DIY recipe entry (v1).

Design: 20 g batch at 15% w/w so the concentrate is exactly 3.00 g and
every material lands on a clean 0.01 g-scale weight. Ambroxan crystals are
dosed by weight and dissolved first; bergamot goes in last.
"""

import os
from pathlib import Path

ENTRY = (
    "Sauvage-inspired 20g EDP, 15% w/w. Weigh concentrate (3.00g): "
    "Calabrian bergamot FCF oil 1.14g (38%), ambroxan crystals 0.96g (32%), "
    "lavender oil 0.45g (15%), Sichuan pepper oil 0.24g (8%), "
    "vanillin (vanilla) 0.15g (5%), star anise oil 0.06g (2%). "
    "Add ambroxan+vanillin to 10g of 17.00g perfumer's alcohol "
    "(96% ethanol); swirl in warm-water bath until clear. Stir in lavender, "
    "pepper, anise, then bergamot last; add remaining 7g alcohol. "
    "Seal amber bottle; macerate dark/cool 21 days, shake 10s daily "
    "days1-7, rest final week; blotter-test days7/14/21, coffee-filter "
    "if hazy. Safety: patch-test inner elbow 24h before wearing; alcohol "
    "flammable-no flame/heat, ventilate while mixing, gloves/eye care; "
    "store upright, dark, cool, labelled, away from children; stop if "
    "irritation."
)


def resolve_output_dir() -> Path:
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def emit(text: str, directory: Path) -> None:
    try:
        directory.mkdir(parents=True, exist_ok=True)
        entry = directory / "entry.txt"
        entry.write_text(text, encoding="utf-8")
        entry.chmod(0o644)
    except OSError:
        pass
    print(text)


if __name__ == "__main__":
    emit(ENTRY, resolve_output_dir())
