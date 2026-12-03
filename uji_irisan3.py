"""Irisan 3 — DER + diferensial vs pustaka cryptography."""
import random
import sys

sys.path.insert(0, ".")

from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives.asymmetric import ec, utils
from cryptography.hazmat.primitives.asymmetric.ec import SECP256R1
from cryptography.hazmat.primitives.hashes import SHA256

import ecdsaku as e
from uji_bersama import U_PUBLIK, X_PRIVAT

lulus = 0


def cek(kondisi, pesan):
    global lulus
    assert kondisi, pesan
    lulus += 1


def cek_galat(fungsi, pesan):
    global lulus
    try:
        fungsi()
    except e.GalatECDSA:
        lulus += 1
        return
    raise AssertionError(f"tidak naik GalatECDSA: {pesan}")


# DER: contoh terkenal A.2.5 SHA-256 "sample" (dari literatur)
r, s = e.tanda_tangani(X_PRIVAT, b"sample")
der = e.ke_der(r, s)
cek(der.hex() == "3046022100efd48b2aacb6a8fd1140dd9cd45e81d69d"
    "2c877b56aaf991c34d0ea84eaf3716022100f7cb1c942d657c41d436"
    "c7a1b6e29f65f3e900dbb9aff4064dc4ab2f843acda8",
    "DER A.2.5 byte-exact")
cek(e.dari_der(der) == (r, s), "DER round-trip")
cek_galat(lambda: e.dari_der(der + b"\x00"), "sisa byte ditolak")
cek_galat(lambda: e.dari_der(b"\x30\x06\x02\x02\x00\x01\x02\x01\x01"),
          "nol berlebih tak minimal ditolak")
cek_galat(lambda: e.dari_der(b"\x31" + der[1:]), "tag salah ditolak")

# Diferensial: tanda tanganku diverifikasi wasit
priv_w = ec.EllipticCurvePrivateNumbers(
    X_PRIVAT,
    ec.EllipticCurvePublicNumbers(U_PUBLIK[0], U_PUBLIK[1],
                                   SECP256R1())).private_key()
pub_w = priv_w.public_key()
try:
    pub_w.verify(der, b"sample", ec.ECDSA(SHA256()))
    cek(True, "wasit memverifikasi DER-ku")
except InvalidSignature:
    cek(False, "wasit memverifikasi DER-ku")

# Tanda tangan acak wasit (k acak) kuterima
rng = random.Random(380)
for putaran in range(15):
    pesan = bytes(rng.randrange(256)
                  for _ in range(rng.randrange(0, 100)))
    der_w = priv_w.sign(pesan, ec.ECDSA(SHA256()))
    r_w, s_w = utils.decode_dss_signature(der_w)
    cek(e.verifikasi(U_PUBLIK, pesan, (r_w, s_w)),
        f"putaran {putaran}: tanda tangan wasit kuterima")
    cek(e.dari_der(der_w) == (r_w, s_w),
        f"putaran {putaran}: DER wasit kuparsing")

# Kunci acak: pasangan wasit, tanda tangani silang
for putaran in range(5):
    priv2 = ec.generate_private_key(SECP256R1())
    angka = priv2.private_numbers()
    x2 = angka.private_value
    u2 = (angka.public_numbers.x, angka.public_numbers.y)
    pesan = f"pesan acak {putaran}".encode()
    r2, s2 = e.tanda_tangani(x2, pesan)
    cek(e.verifikasi(u2, pesan, (r2, s2)),
        f"kunci acak {putaran}: mandiri konsisten")
    try:
        priv2.public_key().verify(
            e.ke_der(r2, s2), pesan, ec.ECDSA(SHA256()))
        cek(True, f"kunci acak {putaran}: wasit menerima")
    except InvalidSignature:
        cek(False, f"kunci acak {putaran}: wasit menerima")

print(f"irisan 3: {lulus} cek lulus")
