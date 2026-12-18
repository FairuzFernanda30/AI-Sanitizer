# Prompt Sanitizer

Middleware CLI ringan berbasis Python untuk menyamarkan data sensitif (email, nomor HP, NIK) sebelum teks dikirim ke LLM, sekaligus mencatat jejak audit terstruktur dalam format JSONL.

## Alur Kerja

```text
[Input Teks Mentah]
        ↓
1. Privacy Sanitizer (Regex + Tokenisasi)
        ↓
2. LLM Call (Mock / API)
        ↓
3. JSONL Audit Logger
        ↓
[Output + logs/audit_log.jsonl]