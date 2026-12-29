#!/usr/bin/env python3
"""Tes cek_intent.py. Jalankan: python3 -m unittest tools.test_cek_intent
atau langsung: python3 tools/test_cek_intent.py"""

import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cek_intent


class TesBacaIntent(unittest.TestCase):
    def test_baca_urutan(self):
        teks = (
            '{ intent: "harga", kata: ["harga", "berapa"] },\n'
            '{ intent: "sapa", kata: ["halo"] },'
        )
        self.assertEqual(
            cek_intent.baca_intent(teks),
            [("harga", ["harga", "berapa"]), ("sapa", ["halo"])],
        )


class TesPeriksa(unittest.TestCase):
    def test_bersih(self):
        daftar = [("harga", ["harga"]), ("sapa", ["halo", "hai"])]
        self.assertEqual(cek_intent.periksa(daftar), [])

    def test_duplikat_antar_intent(self):
        daftar = [("harga", ["berapa"]), ("jam-buka", ["berapa"])]
        masalah = cek_intent.periksa(daftar)
        self.assertEqual(len(masalah), 1)
        self.assertIn("tidak akan pernah menang", masalah[0])

    def test_tertutup_awalan(self):
        daftar = [("pembayaran", ["bayar"]), ("cara-pesan", ["bayar dimana"])]
        masalah = cek_intent.periksa(daftar)
        self.assertEqual(len(masalah), 1)
        self.assertIn("tertutup", masalah[0])

    def test_yang_panjang_dulu_aman(self):
        daftar = [("cara-pesan", ["bayar dimana"]), ("pembayaran", ["bayar"])]
        self.assertEqual(cek_intent.periksa(daftar), [])

    def test_tanda_baca_tidak_akan_cocok(self):
        daftar = [("pembayaran", ["e-wallet"])]
        masalah = cek_intent.periksa(daftar)
        self.assertEqual(len(masalah), 1)
        self.assertIn("normalisasi", masalah[0])

    def test_huruf_besar_tidak_akan_cocok(self):
        daftar = [("pembayaran", ["QRIS"])]
        self.assertEqual(len(cek_intent.periksa(daftar)), 1)

    def test_intent_kosong(self):
        self.assertEqual(len(cek_intent.periksa([("harga", [])])), 1)

    def test_tidak_ada_intent(self):
        self.assertEqual(len(cek_intent.periksa([])), 1)


if __name__ == "__main__":
    unittest.main()
