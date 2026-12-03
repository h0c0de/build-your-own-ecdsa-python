"""Irisan 1 — aritmetika kurva P-256 & hukum grup."""
import sys

sys.path.insert(0, ".")

import ecdsaku as e
from uji_bersama import U_PUBLIK, X_PRIVAT

lulus = 0


def cek(kondisi, pesan):
    global lulus
    assert kondisi, pesan
    lulus += 1


cek(e.di_kurva(e.G), "G di kurva")
cek(e.kunci_publik(X_PRIVAT) == U_PUBLIK,
    "A.2.5: xG == U persis (Ux, Uy)")
cek(e.titik_kali(1) == e.G, "1G = G")
cek(e.titik_kali(2) == e.titik_tambah(e.G, e.G), "2G = G+G")
cek(e.titik_kali(e.N) is None, "nG = tak-hingga")
cek(e.titik_kali(e.N - 1) == (e.GX, (-e.GY) % e.P), "(n-1)G = -G")
cek(e.titik_kali(e.N + 1) == e.G, "(n+1)G = G")
cek(e.titik_tambah(e.titik_kali(12345), e.titik_kali(67890))
    == e.titik_kali(12345 + 67890), "distributif skalar")
cek(not e.di_kurva((1, 1)), "titik asing ditolak di_kurva")

print(f"irisan 1: {lulus} cek lulus")
