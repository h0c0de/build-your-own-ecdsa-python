# Rencana — Build 38: ECDSA P-256 + RFC 6979

Sumber: teks RFC 6979 utuh (di `../ecdsa-ref/rfc6979.txt`)
untuk nonce deterministik + vektor Appendix A.2.5; parameter
kurva NIST P-256 dari FIPS 186-4 / SEC 2.
Wasit: vektor resmi A.2.5 (k, r, s terpaku byte-exact) +
diferensial pustaka `cryptography` 50.0.2
(venv `../ecdsa-ref/venv`).

## Lingkup

- Aritmetika kurva P-256 dari nol: titik afin, tambah,
  ganda, kali skalar (pow modular bawaan untuk invers).
- RFC 6979 §3.2 utuh: bits2int/bits2octets/int2octets +
  HMAC-DRBG penghasil k — deterministik, tanpa RNG.
- Tanda tangani & verifikasi ECDSA (FIPS 186-4), enkode
  DER ECDSA-Sig-Value (dan parser ketatnya).
- Hash yang didukung mengikuti vektor: SHA-1/224/256/384/512
  lewat hashlib (keluarga SHA-2 = build 26; di sini subjeknya
  kurva + protokol).
- Pendidikan semata — BUKAN untuk data sungguhan (bukan
  constant-time; kebocoran waktu = kunci bocor).

## Irisan

- [x] Irisan 1 — kurva: pasangan kunci A.2.5 direproduksi
      (xG = U persis), hukum grup (nG tak-hingga, dsb.).
- [x] Irisan 2 — tanda tangan deterministik: k, r, s
      byte-exact untuk vektor A.2.5 (SHA-256 "sample"/"test"
      + hash lain); verifikasi menerima yang sah, menolak
      yang dirusak.
- [x] Irisan 3 — DER + diferensial: tanda tangan DER-ku
      diverifikasi pustaka `cryptography`, tanda tangan
      acak mereka kuterima; kunci/pesan acak dua arah;
      DER rusak ditolak.
- [x] README + CATATAN lengkap. Total 86 cek (9+31+46),
      semua lulus.
- [x] Terbit di github.com/h0c0de/build-your-own-ecdsa-python
