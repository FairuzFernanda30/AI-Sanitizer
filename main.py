from sanitizer import sanitize_text
from logger import write_audit_log


def mock_llm_call(prompt: str) -> str:
    return f"[MOCK LLM RESPONSE] Pesan diterima dengan aman. Panjang input: {len(prompt)} karakter."


def main():
    raw_input = (
        "Halo, tolong cek data pelamar atas nama Budi. "
        "Email: budi.santoso@example.com, No HP: 081234567890, "
        "NIK: 3273010101990001."
    )

    print("=== INPUT ASLI ===")
    print(raw_input)

    sanitized, summary, _ = sanitize_text(raw_input)

    print("\n=== SETELAH SANITASI ===")
    print(sanitized)
    print("Ringkasan Entitas Disaring:", summary)

    llm_output = mock_llm_call(sanitized)
    log_path = write_audit_log(
        sanitized_input=sanitized,
        entities_redacted=summary,
        llm_output=llm_output,
        status="success",
    )

    print("\n=== OUTPUT ===")
    print(llm_output)
    print(f"\nLog audit tersimpan di: {log_path}")


if __name__ == "__main__":
    main()