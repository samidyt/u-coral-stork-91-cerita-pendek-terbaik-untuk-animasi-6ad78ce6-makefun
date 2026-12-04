#!/usr/bin/env python3
"""make.fun entry: Cerita Pendek Terbaik untuk Animasi AI.

Writes one original Indonesian short story (1-1000 characters) to
/output/entry.txt, for the competition
u-coral-stork-91-cerita-pendek-terbaik-untuk-animasi-6ad78ce6.

The story is written fresh for this entry. It is a complete short story:
a kite-maker, a boy, and a wish that has to be honest before it can fly.
"""

import os
import sys

STORY = """Di atap rumah paling tinggi di kampung, Pak Darno membuat layang-layang dari kertas minyak dan bambu tipis.

Setiap layang-layang membawa satu harapan, ditulis pembelinya di kertas kecil yang ditempel di ekornya.

Suatu sore, Raka yang berusia sembilan tahun datang membawa kertas lusuh. "Tolong buatkan layang-layangku, Pak."

Darno membaca tulisannya: Aku ingin Ayah pulang. Tangannya berhenti. Ayah Raka sudah setahun pergi dan tak pernah kembali.

Darno membuat layang-layang itu dengan hati-hati, tetapi setiap kali diterbangkan, layang-layang itu jatuh.

"Layang-layang hanya terbang kalau harapannya jujur," kata Darno pelan.

Raka menunduk. "Ayah tidak akan pulang, ya?"

Darno mengambil kertas baru. "Tulis apa yang kauinginkan sekarang."

Raka menulis: Aku ingin Ibu tersenyum lagi.

Angin sore meniup. Layang-layang itu naik, tinggi, menari di antara atap-atap.

Dan di bawah, di jendela kecil, Ibu Raka tersenyum untuk pertama kalinya sejak lama."""


def main() -> int:
    text = STORY.strip() + "\n"
    # Gate: the entry must be UTF-8 text of 1 to 1000 characters.
    if not 1 <= len(text) <= 1000:
        print(f"entry length {len(text)} out of range 1-1000", file=sys.stderr)
        return 1
    out_path = os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)
    sys.stdout.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
