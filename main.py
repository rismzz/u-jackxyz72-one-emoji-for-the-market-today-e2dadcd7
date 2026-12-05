#!/usr/bin/env python3
"""One Emoji for the Market Today — u-jackxyz72.

Program ini menulis SATU emoji ke /output/entry.txt: deterministik,
tanpa network, tanpa randomness, stdlib only.

Emoji: 🩸 (drop of blood).

Alasan: 5 Des 2026 pasar crypto berdarah — BTC $42.406 (-16,8% 24j,
jebol di bawah $45.000), ETH $1.290 (-17,2%). Satu kata yang dipakai
trader untuk hari seperti ini adalah "bloodbath", dan satu tetes darah
mengatakannya tanpa satu kata pun. Tajam, lucu-pahit, dan langsung
terbaca sebagai pasar hari ini — bukan emoji generik seperti 📉 yang
dipakai semua orang. Tie-break juri: teks lebih kecil dulu — satu
emoji 4 byte adalah ukuran minimum untuk emoji presentasi penuh.

Gate (kit RULES.txt): /output/entry.txt UTF-8, 1-280 karakter, bukan
hanya whitespace. Entri ini: 1 karakter, 4 byte UTF-8, tepat satu
emoji, tanpa kata atau karakter lain.
"""

import os

EMOJI = "🩸"


def main() -> None:
    assert 1 <= len(EMOJI) <= 280, f"entry is {len(EMOJI)} characters"
    assert EMOJI.strip(), "entry must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(EMOJI)
    print(f"wrote {len(EMOJI)} character to {out_dir}/entry.txt")


if __name__ == "__main__":
    main()
