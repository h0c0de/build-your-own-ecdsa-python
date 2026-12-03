"""Irisan 2 — k deterministik & tanda tangan vektor A.2.5."""
import hashlib
import sys

sys.path.insert(0, ".")

import ecdsaku as e
from uji_bersama import U_PUBLIK, VEKTOR, X_PRIVAT

lulus = 0
HASH = {"sha1": hashlib.sha1, "sha224": hashlib.sha224,
        "sha256": hashlib.sha256, "sha384": hashlib.sha384,
        "sha512": hashlib.sha512}


def cek(kondisi, pesan):
    global lulus
    assert kondisi, pesan
    lulus += 1


for (nama, pesan), (k_ref, r_ref, s_ref) in VEKTOR.items():
    hf = HASH[nama]
    h1 = hf(pesan).digest()
    k = next(e.hasilkan_k(X_PRIVAT, h1, hf))
    cek(k == k_ref, f"{nama}/{pesan}: k byte-exact")
    cek(e.tanda_tangani(X_PRIVAT, pesan, hf) == (r_ref, s_ref),
        f"{nama}/{pesan}: (r, s) byte-exact")
    cek(e.verifikasi(U_PUBLIK, pesan, (r_ref, s_ref), hf),
        f"{nama}/{pesan}: verifikasi vektor resmi")

# Deterministik: dua kali tanda tangan identik
cek(e.tanda_tangani(X_PRIVAT, b"sample")
    == e.tanda_tangani(X_PRIVAT, b"sample"),
    "deterministik penuh (tanpa RNG)")

# Yang dirusak selalu gagal
r, s = e.tanda_tangani(X_PRIVAT, b"sample")
cek(not e.verifikasi(U_PUBLIK, b"sample!", (r, s)), "pesan beda")
cek(not e.verifikasi(U_PUBLIK, b"sample", (r, (s + 1) % e.N)),
    "s digeser")
cek(not e.verifikasi(U_PUBLIK, b"sample", ((r + 1) % e.N, s)),
    "r digeser")
cek(not e.verifikasi(e.kunci_publik(12345), b"sample", (r, s)),
    "kunci publik beda")
cek(not e.verifikasi(U_PUBLIK, b"sample", (0, s)), "r = 0 ditolak")
cek(not e.verifikasi(U_PUBLIK, b"sample", (r, e.N)), "s = n ditolak")

print(f"irisan 2: {lulus} cek lulus")
