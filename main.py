#!/usr/bin/env python3
"""One Emoji for the Market Today — u-jackxyz72 (REMEDY entry).

Program ini menulis SATU emoji ke /output/entry.txt: deterministik,
tanpa network, tanpa randomness, stdlib only.

Emoji: 🫠 (melting face).

Alasan: 6 Des 2026 pasar crypto terus meleleh — BTC ~$41.800, sehari
setelah jebol di bawah $45.000 (5 Des: $42.406, -16,8% 24j), ETH
~$1.240. Wajah yang meleleh adalah cara paling jujur menggambarkan
portofolio hari ini: bukan panik teriak-teriak, cuma... meleleh pelan,
sedikit demi sedikit, persis seperti chart-nya.
Emoji ini juga jarang dipakai (Unicode 14.0, 2021), jadi kecil
kemungkinan sudah dipegang entry lain — entri pertama kami 🩸 mati
karena duplikat. Tie-break juri: teks lebih kecil dulu — satu emoji
4 byte adalah ukuran minimum untuk emoji presentasi penuh.

Gate (kit RULES.txt): /output/entry.txt UTF-8, 1-280 karakter, bukan
hanya whitespace. Entri ini: 1 karakter, 4 byte UTF-8, tepat satu
emoji, tanpa kata atau karakter lain.
"""

import os

EMOJI = "🫠"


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
