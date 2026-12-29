#!/usr/bin/env python3
"""Periksa daftar kata kunci intent di logic.js tanpa menjalankannya.

Kenapa perlu: cocokkanIntent() memeriksa intent dari atas ke bawah dan
mencocokkan kata kunci sebagai awalan kata (" " + kata). Akibatnya ada
tiga kesalahan yang diam-diam membuat kata kunci tidak pernah terpakai:

1. Kata kunci yang sama muncul di dua intent: yang belakangan tidak
   akan pernah menang.
2. Kata kunci belakangan diawali kata kunci yang lebih dulu, misalnya
   "bayar" sebelum "bayar dimana": yang panjang tidak akan pernah menang.
3. Kata kunci mengandung huruf besar atau tanda baca, misalnya
   "e-wallet": teks pelanggan dinormalisasi jadi huruf kecil tanpa
   tanda baca, jadi kata kunci seperti itu tidak akan pernah cocok.

Pakai:  python3 tools/cek_intent.py [path/logic.js]
Keluar dengan kode 1 kalau ada masalah, 0 kalau bersih.
Hanya membaca file sebagai teks; tidak menjalankan kode JavaScript.
"""

import re
import sys

POLA_GRUP = re.compile(
    r'\{\s*intent:\s*"([^"]+)"\s*,\s*kata:\s*\[([^\]]*)\]\s*\}'
)
POLA_KATA = re.compile(r'"([^"]*)"')


def baca_intent(teks):
    """Kembalikan [(intent, [kata, ...]), ...] sesuai urutan di file."""
    hasil = []
    for cocok in POLA_GRUP.finditer(teks):
        kata = POLA_KATA.findall(cocok.group(2))
        hasil.append((cocok.group(1), kata))
    return hasil


def periksa(daftar):
    masalah = []
    if not daftar:
        return ["tidak ada intent terbaca, periksa format INTENT_KEYWORDS"]
    terlihat = {}  # kata -> intent pertama yang memakainya
    urutan = []  # (kata, intent) sesuai urutan pemeriksaan chatbot
    for intent, kata_list in daftar:
        if not kata_list:
            masalah.append(f'intent "{intent}" tidak punya kata kunci')
        for kata in kata_list:
            if kata != kata.lower() or re.search(r"[^a-z0-9 ]", kata):
                masalah.append(
                    f'kata kunci "{kata}" (intent {intent}) mengandung huruf '
                    "besar/tanda baca, tidak akan pernah cocok sesudah "
                    "normalisasi; tulis huruf kecil tanpa tanda baca"
                )
            if not kata.strip():
                masalah.append(f'intent "{intent}" punya kata kunci kosong')
                continue
            if kata in terlihat:
                masalah.append(
                    f'kata kunci "{kata}" dipakai intent {terlihat[kata]} dan '
                    f"{intent}; yang belakangan tidak akan pernah menang"
                )
            else:
                terlihat[kata] = intent
            for kata_dulu, intent_dulu in urutan:
                if kata != kata_dulu and kata.startswith(kata_dulu):
                    masalah.append(
                        f'kata kunci "{kata}" (intent {intent}) tertutup '
                        f'"{kata_dulu}" (intent {intent_dulu}) yang diperiksa '
                        "lebih dulu; pindahkan yang lebih panjang ke atas "
                        "atau hapus salah satu"
                    )
                    break
            urutan.append((kata, intent))
    return masalah


def main(argv):
    path = argv[1] if len(argv) > 1 else "logic.js"
    try:
        with open(path, encoding="utf-8") as f:
            teks = f.read()
    except OSError as e:
        print(f"tidak bisa membaca {path}: {e}")
        return 2
    daftar = baca_intent(teks)
    masalah = periksa(daftar)
    total_kata = sum(len(k) for _, k in daftar)
    if masalah:
        for m in masalah:
            print("MASALAH:", m)
        print(f"{len(masalah)} masalah dari {len(daftar)} intent, {total_kata} kata kunci.")
        return 1
    print(f"Bersih: {len(daftar)} intent, {total_kata} kata kunci, tidak ada yang tertutup/duplikat.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
