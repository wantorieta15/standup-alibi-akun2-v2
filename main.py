"""Standup Alibi Sprint -- Akun 2 (@wantorieta15) -- v2.

Satu baris alasan telat standup, ditulis ke entry.txt.
Pure stdlib. Teks disusun dari fragmen bernama, lalu
divalidasi panjang + sha256 sebelum ditulis.
"""

import hashlib
import os

EXPECTED_SHA256 = "aff2c846869405abd00a594f23e41aae8b14bf7093d6730e06ce07dca2f4284c"
EXPECTED_CHARS = 117

FRAGMENT_OPENING = "I missed standup because "
FRAGMENT_DEVICE = "my smart lock updated overnight, "
FRAGMENT_TWIST = "forgot my face, "
FRAGMENT_PUNCHLINE = "and now only opens for the previous tenant."

FRAGMENTS = (
    FRAGMENT_OPENING,
    FRAGMENT_DEVICE,
    FRAGMENT_TWIST,
    FRAGMENT_PUNCHLINE,
)


def assemble_alibi(parts=FRAGMENTS):
    """Gabung fragmen bernama menjadi satu baris alibi."""
    return "".join(parts)


def validate_alibi(text):
    """Pastikan panjang teks dan sha256 output (teks + newline) benar."""
    if len(text) != EXPECTED_CHARS:
        raise ValueError("panjang alibi %d, harap %d" % (len(text), EXPECTED_CHARS))
    digest = hashlib.sha256((text + "\n").encode("utf-8")).hexdigest()
    if digest != EXPECTED_SHA256:
        raise ValueError("sha256 entry.txt tidak cocok: %s" % digest)
    return text


def resolve_output_dir():
    """Direktori output dari env, fallback /output."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def write_entry(text, out_dir=None):
    """Validasi lalu tulis teks + trailing newline ke entry.txt."""
    checked = validate_alibi(text)
    target_dir = out_dir or resolve_output_dir()
    os.makedirs(target_dir, exist_ok=True)
    path = os.path.join(target_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(checked + "\n")
    os.chmod(path, 0o644)
    return path


def main():
    alibi = assemble_alibi()
    write_entry(alibi)


if __name__ == "__main__":
    main()
