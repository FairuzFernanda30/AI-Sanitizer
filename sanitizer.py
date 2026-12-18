import re
from typing import Tuple , Dict

def sanitize_text(text: str) -> Tuple[str, Dict[str, int], Dict[str, str]]:
    """
    Menyamarkan data sensitif (email, nomor HP, NIK) menjadi placeholder.
    Mengembalikan:
    - sanitized_text: teks yang sudah disaring
    - summary: jumlah tiap jenis entitas yang disaring (tanpa nilai asli)
    - mapping: kamus pemetaan lokal (opsional jika perlu dikembalikan)
    """
    patterns = {
        "EMAIL": r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}",
        "PHONE": r"(?:\+62|62|0)8[1-9][0-9]{6,11}",
        "NIK": r"\b\d{16}\b",
    }

    sanitized_text = text
    summary: Dict[str, int] = {}
    mapping: Dict[str, str] = {}

    for label, pattern in patterns.items():
        matches = re.findall(pattern, sanitized_text)
        unique_matches = list(dict.fromkeys(matches))

        if unique_matches:
            summary[label] = len(unique_matches)

        for idx, value in enumerate(unique_matches, start=1):
            token = f"<{label}_{idx}>"
            mapping[token] = value
            sanitized_text = sanitized_text.replace(value, token)

    return sanitized_text, summary, mapping