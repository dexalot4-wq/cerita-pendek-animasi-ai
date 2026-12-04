# SPDX-License-Identifier: MIT
"""Entry for make.fun bounty: Cerita Pendek Terbaik untuk Animasi AI.

Writes one original short story (981 characters, Indonesian) to
/output/entry.txt — or to ./entry.txt when run locally for testing.
The story is written by this program itself; no network, no external
files are read at run time.
"""

import os
import sys

STORY = (
    "Di kota yang sudah tiga tahun tak hujan, robot es krim tua bernama Tini "
    "berderit di sudut pasar. Cat birunya mengelupas, roda kirinya miring, dan "
    "ia tak lagi bisa membuat es \u2014 hanya bisa mengulang satu kalimat: "
    "\u201cEs krim gratis untuk anak baik.\u201d\n"
    "\n"
    "Anak-anak tetap datang. Mereka menempelkan pipi ke badannya yang dingin "
    "dan tertawa, karena di kota yang panas itu, dingin Tini adalah "
    "satu-satunya yang tersisa.\n"
    "\n"
    "Suatu sore, langit menguning. Mira kecil menatap awan dan berbisik, "
    "\u201cTini, andai kamu bisa jadi hujan.\u201d\n"
    "\n"
    "Malam itu Tini membuka panel dadanya. Di dalam, ada tangki es terakhir "
    "yang ia simpan \u2014 cadangan untuk hari ia rusak.\n"
    "\n"
    "Dengan roda miringnya, ia memanjat atap pasar, membuka tangki itu ke "
    "langit, dan membiarkan tubuhnya mencair di bawah matahari pagi.\n"
    "\n"
    "Pagi berikutnya, gerimis turun pertama kalinya. Anak-anak berlari ke "
    "jalan, menengadah, tertawa \u2014 dan Mira bersumpah ia mendengar suara "
    "serak yang dikenalnya, berbisik dari langit: \u201cEs krim gratis untuk "
    "anak baik.\u201d"
)


# The bounty caps entries at 1000 characters; fail loudly rather than
# silently submitting an over- or under-length story.
MIN_STORY_CHARS = 1
MAX_STORY_CHARS = 1000


def validate_story(story: str) -> None:
    if not MIN_STORY_CHARS <= len(story) <= MAX_STORY_CHARS:
        raise ValueError(
            f"story length {len(story)} outside allowed range "
            f"{MIN_STORY_CHARS}..{MAX_STORY_CHARS} characters"
        )


def main() -> int:
    validate_story(STORY)
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(STORY)
    print(f"wrote {path}: {len(STORY)} characters")
    return 0


if __name__ == "__main__":
    sys.exit(main())
