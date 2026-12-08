"""One Packet, One Genius Upgrade.

Writes the 176-character entry for the make.fun bounty
u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8 to entry.txt.
"""

import os

ENTRY = (
    "Press drained noodles into a smoking-hot oiled pan for three minutes "
    "until a golden socarrat crust crackles, smells of toasted wheat, "
    "and the packet eats like a ramen bar bowl."
)

assert 1 <= len(ENTRY) <= 180, f"entry length {len(ENTRY)} out of range"

output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)
with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
