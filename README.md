# Build Your Own ECDSA (P-256 + RFC 6979)

Implementasi ECDSA atas kurva NIST P-256 dari nol dengan
Python murni, dengan nonce deterministik RFC 6979
(HMAC-DRBG — tanpa RNG) dan enkode DER ECDSA-Sig-Value.

Bagian dari seri *build-your-own-x* (build ke-38).

> **Pendidikan semata** — bukan constant-time; pada ECDSA
> kebocoran waktu berarti kebocoran kunci. Jangan pakai
> untuk data sungguhan.

## Isi

- `ecdsaku.py` — implementasinya: aritmetika titik P-256,
  `hasilkan_k` (§3.2), `tanda_tangani`, `verifikasi`,
  `ke_der` / `dari_der`.
- `uji_bersama.py` — vektor resmi RFC 6979 Appendix A.2.5.
- `uji_irisan1.py` — kurva: pasangan kunci resmi
  direproduksi, hukum grup.
- `uji_irisan2.py` — 8 vektor A.2.5 byte-exact di k, r, s
  (SHA-1/224/256/384/512); penolakan perusakan.
- `uji_irisan3.py` — DER byte-exact + diferensial dua arah
  vs pustaka `cryptography`.
- `CATATAN.md` — konsep inti dan temuan.
- `RENCANA.md` — rencana irisan dan pagar selesai.

## Bukti

- **86 cek, semua lulus**, termasuk seluruh vektor uji
  resmi RFC 6979 A.2.5 dan verifikasi silang dengan
  `cryptography` 50.0.2: tanda tangan DER dari build ini
  diterima pustaka tersebut, dan tanda tangan acaknya
  diterima build ini.

## Menjalankan uji

```bash
python3 -m venv venv && venv/bin/pip install cryptography
venv/bin/python uji_irisan1.py
venv/bin/python uji_irisan2.py
venv/bin/python uji_irisan3.py
```

## Contoh pakai

```python
from ecdsaku import ke_der, kunci_publik, tanda_tangani, verifikasi

x = 0xC9AFA9D8_45BA7516_6B5C2157_67B1D693_4E50C3DB_36E89B12_7B8A622B_120F6721
u = kunci_publik(x)
r, s = tanda_tangani(x, b"sample")          # deterministik
assert verifikasi(u, b"sample", (r, s))
der = ke_der(r, s)                          # siap kawat
```
