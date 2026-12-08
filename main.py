"""One Packet, One Genius Upgrade.

Writes one vivid sentence (176 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt: the single best real-world upgrade that
turns a packet of instant noodles into a restaurant-grade bowl.

The upgrade is a transplant from Spanish paella technique: press the
drained noodles into a smoking-hot oiled pan and leave them alone for
three minutes so a golden socarrat crust forms -- crackling, smelling
of toasted wheat, turning the packet into a ramen-bar bowl.
"""

import os

ENTRY = (
    "Press drained noodles into a smoking-hot oiled pan for three minutes "
    "until a golden socarrat crust crackles, smells of toasted wheat, and "
    "the packet eats like a ramen bar bowl."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 180:
        raise ValueError(
            "entry must be 1-180 characters, got %d" % len(ENTRY)
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
