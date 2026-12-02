"""Standup Alibi Sprint -- revisi Akun 2 (@wantorieta15).

Satu baris alasan telat standup, ditulis ke entry.txt.
Struktur revisi: klausa berlabel dalam pipeline bertahap
(ekstrak -> rangkai -> periksa panjang -> periksa digest -> tulis).
Pure stdlib, tanpa dependensi.
"""

import hashlib
import os
from pathlib import Path

TARGET_SHA256 = "aff2c846869405abd00a594f23e41aae8b14bf7093d6730e06ce07dca2f4284c"
TARGET_LENGTH = 117

# Klausa berlabel (label, potongan teks). Batas potongan sengaja
# berbeda dari builder: pemotongan mengikuti irama kalimat,
# bukan mengikuti fragmen semantik aslinya.
CLAUSES = (
    ("setup", "I missed standup"),
    ("cause", " because my smart lock"),
    ("overnight", " updated overnight, forgot"),
    ("twist", " my face, and now only"),
    ("punchline", " opens for the previous tenant."),
)


def extract_text(clauses):
    """Ambil hanya teks dari tiap klausa berlabel, buang labelnya."""
    pieces = []
    for _label, piece in clauses:
        pieces.append(piece)
    return "".join(pieces)


def check_length(text):
    """Tolak teks yang panjangnya bukan 117 karakter."""
    actual = len(text)
    if actual != TARGET_LENGTH:
        raise ValueError("panjang alibi %d, harap %d" % (actual, TARGET_LENGTH))
    return actual


def check_digest(text):
    """Tolak teks yang sha256 (teks + newline) bukan target."""
    payload = (text + "\n").encode("utf-8")
    digest = hashlib.sha256(payload).hexdigest()
    if digest != TARGET_SHA256:
        raise ValueError("sha256 entry.txt tidak cocok: %s" % digest)
    return digest


def render_entry(clauses=CLAUSES):
    """Pipeline: ekstrak -> rangkai -> periksa panjang -> periksa digest."""
    sentence = extract_text(clauses)
    check_length(sentence)
    check_digest(sentence)
    return sentence


def output_path():
    """Lokasi entry.txt dari env MAKEFUN_OUTPUT_DIR, fallback /output."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(base) / "entry.txt"


def emit_entry(sentence):
    """Tulis kalimat + trailing newline, mode 0644 (bukan atomic-write)."""
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    with target.open("w", encoding="utf-8") as handle:
        handle.write(sentence + "\n")
    os.chmod(target, 0o644)
    return target


def main():
    emit_entry(render_entry())


if __name__ == "__main__":
    main()
