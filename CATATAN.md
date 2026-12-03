# Catatan — Build 38: ECDSA P-256 + RFC 6979

## Konsep inti

- ECDSA menandatangani dengan pasangan (r, s): r dari titik
  sesaat kG, s mengikat hash pesan dan kunci privat lewat k.
  Seluruh keamanan bertumpu pada k: k yang bocor, berulang,
  atau bisa ditebak = kunci privat terhitung dari satu
  persamaan. Inilah kegagalan legendaris (konsol game
  terkenal diretas karena k konstan).
- RFC 6979 mengganti RNG dengan HMAC-DRBG yang disemai
  kunci privat + hash pesan: k yang sama untuk pesan yang
  sama (aman, karena r ikut berubah bersama pesan), mustahil
  ditebak tanpa kunci, dan — untuk pengujian — terpaku
  byte-exact oleh vektor resmi.
- Verifikasi tidak membutuhkan k: dari (r, s) dihitung
  u1 = z/s dan u2 = r/s, lalu diperiksa absis u1·G + u2·U.
  Karena itu tanda tangan RFC 6979 dapat diverifikasi
  penverifikasi ECDSA mana pun — nonce adalah urusan
  penanda tangan semata.

## Temuan

- Delapan vektor A.2.5 (lima hash × "sample", tiga × "test")
  cocok pada k, r, DAN s sekaligus — tiga nilai itu menguji
  tiga lapis berbeda: HMAC-DRBG (k), aritmetika kurva (r),
  dan persamaan tanda tangan (s). Satu kesalahan kecil di
  bits2octets (pengurangan n bersyarat) akan menggeser
  semuanya sekaligus.
- bits2int memotong hash dari kiri bila lebih panjang dari
  qlen (kasus SHA-512: 512 -> 256 bit) — vektor SHA-512
  adalah satu-satunya yang melatih jalur pemotongan itu,
  dan ia lulus.
- DER itu ketat dengan caranya sendiri: INTEGER harus
  minimal dan berpeluang berawalan 0x00 justru agar tidak
  dibaca negatif. Parser di sini menolak nol berlebih dan
  sisa byte — pustaka wasit lebih longgar, jadi uji
  ketegasan hanya dijalankan satu arah (milikku menolak).
- API `cryptography` 50.x membangun kunci dari numbers
  lewat `.private_key()` pada objek numbers-nya; pola lama
  `from_private_numbers` di kelas kunci sudah tidak ada.

## Hasil uji

- Irisan 1: 9 cek — xG mereproduksi U resmi A.2.5 persis;
  hukum grup (nG tak-hingga, (n−1)G = −G, distributif).
- Irisan 2: 31 cek — 8 vektor A.2.5 byte-exact (k, r, s) +
  terverifikasi; determinisme; 6 kelas perusakan ditolak.
- Irisan 3: 46 cek — DER A.2.5 byte-exact; DER-ku
  diverifikasi `cryptography`; 15 tanda tangan acak wasit
  kuterima; 5 kunci acak silang dua arah; DER rusak ditolak.

Total: **86 cek, semua lulus.**
