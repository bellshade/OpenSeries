"""Testing untuk modul OpenSeries.matematika.

File ini menjawab issue #104 (Penambahan testing math): modul matematika
sebelumnya belum punya file testing, padahal fisika dan bilangan_istimewa
sudah punya. Setiap kelas di bawah menguji satu fungsi: nilai yang benar,
kasus tepi (nol, list kosong, nilai negatif), dan tipe data yang salah
(fungsi-fungsi OpenSeries mengembalikan objek ErrorTipeData, bukan
melempar exception, jadi yang dicek adalah tipe hasil kembaliannya).
"""

import math
import unittest

from OpenSeries.matematika import (
    derajat_ke_radian,
    diameter_lingkaran,
    distribusi_binomial,
    euler_pi,
    faktorial,
    faktor_prima,
    fpb,
    gradian_ke_radian,
    hitung_jumlah_deret,
    integral,
    keliling_lingkaran,
    kombinasi,
    luas_lingkaran,
    permutasi,
    persamaan_kuadrat,
    radian_ke_derajat,
    radian_ke_gradian,
    rata_rata,
    transpose_matriks,
    turunan,
)
from OpenSeries.util.error import Error, ErrorTipeData


class TestKonversiSudut(unittest.TestCase):
    """Konversi radian, derajat, dan gradian."""

    def test_radian_ke_derajat(self):
        self.assertTrue(math.isclose(radian_ke_derajat(math.pi), 180.0))
        self.assertEqual(radian_ke_derajat(0), 0)

    def test_derajat_ke_radian(self):
        self.assertTrue(math.isclose(derajat_ke_radian(180), math.pi))
        self.assertEqual(derajat_ke_radian(0), 0)

    def test_radian_ke_gradian(self):
        self.assertTrue(math.isclose(radian_ke_gradian(math.pi), 200.0))

    def test_gradian_ke_radian(self):
        self.assertTrue(math.isclose(gradian_ke_radian(200), math.pi))

    def test_tipe_data_salah(self):
        self.assertIsInstance(radian_ke_derajat("180"), ErrorTipeData)
        self.assertIsInstance(derajat_ke_radian("pi"), ErrorTipeData)


class TestLingkaran(unittest.TestCase):
    """Luas, keliling, dan diameter lingkaran."""

    def test_luas_lingkaran(self):
        self.assertTrue(math.isclose(luas_lingkaran(1), math.pi))
        self.assertTrue(math.isclose(luas_lingkaran(7), math.pi * 49))

    def test_keliling_lingkaran(self):
        self.assertTrue(math.isclose(keliling_lingkaran(1), 2 * math.pi))

    def test_diameter_lingkaran(self):
        self.assertEqual(diameter_lingkaran(7), 14)
        self.assertEqual(diameter_lingkaran(0), 0)

    def test_tipe_data_salah(self):
        self.assertIsInstance(luas_lingkaran("7"), ErrorTipeData)
        self.assertIsInstance(keliling_lingkaran("7"), ErrorTipeData)
        self.assertIsInstance(diameter_lingkaran("7"), ErrorTipeData)


class TestPersamaanKuadrat(unittest.TestCase):
    """Akar persamaan kuadrat a*x^2 + b*x + c = 0."""

    def test_dua_akar_nyata(self):
        # x^2 - 5x + 6 = 0 punya akar 3 dan 2, fungsi mengembalikan akar pertama
        self.assertEqual(persamaan_kuadrat(1, -5, 6), 3.0)

    def test_akar_kembar(self):
        # x^2 - 4x + 4 = 0 punya akar kembar 2
        self.assertEqual(persamaan_kuadrat(1, -4, 4), 2.0)

    def test_tidak_ada_akar_nyata(self):
        # x^2 + 1 = 0 diskriminannya negatif
        self.assertIsInstance(persamaan_kuadrat(1, 0, 1), Error)

    def test_tipe_data_salah(self):
        self.assertIsInstance(persamaan_kuadrat("1", -5, 6), ErrorTipeData)


class TestRataRata(unittest.TestCase):
    """Nilai rata-rata dari list bilangan."""

    def test_rata_rata_biasa(self):
        self.assertEqual(rata_rata([2, 4, 6]), 4.0)
        self.assertEqual(rata_rata([10]), 10.0)

    def test_list_kosong(self):
        self.assertIsInstance(rata_rata([]), Error)

    def test_isi_bukan_angka(self):
        self.assertIsInstance(rata_rata([1, "2", 3]), ErrorTipeData)

    def test_bukan_list(self):
        self.assertIsInstance(rata_rata(10), ErrorTipeData)


class TestFaktorialPermutasiKombinasi(unittest.TestCase):
    """Faktorial, permutasi, dan kombinasi."""

    def test_faktorial(self):
        self.assertEqual(faktorial(0), 1)
        self.assertEqual(faktorial(5), 120)

    def test_faktorial_negatif(self):
        self.assertIsInstance(faktorial(-1), Error)

    def test_faktorial_tipe_data_salah(self):
        self.assertIsInstance(faktorial(2.5), ErrorTipeData)

    def test_permutasi(self):
        # 5P2 = 5 x 4 = 20
        self.assertEqual(permutasi(5, 2), 20.0)

    def test_kombinasi(self):
        # 5C2 = 10
        self.assertEqual(kombinasi(5, 2), 10.0)

    def test_permutasi_kombinasi_tipe_data_salah(self):
        self.assertIsInstance(permutasi("5", 2), ErrorTipeData)
        self.assertIsInstance(kombinasi(5, "2"), ErrorTipeData)


class TestFpbDanFaktorPrima(unittest.TestCase):
    """Faktor persekutuan terbesar dan faktorisasi prima."""

    def test_fpb(self):
        self.assertEqual(fpb(12, 18), 6)
        self.assertEqual(fpb(7, 5), 1)

    def test_fpb_tipe_data_salah(self):
        self.assertIsInstance(fpb("12", 18), ErrorTipeData)

    def test_faktor_prima(self):
        self.assertEqual(faktor_prima(60), [2, 2, 3, 5])
        self.assertEqual(faktor_prima(13), [13])
        self.assertEqual(faktor_prima(1), [])

    def test_faktor_prima_negatif(self):
        self.assertIsInstance(faktor_prima(-10), Error)

    def test_faktor_prima_tipe_data_salah(self):
        self.assertIsInstance(faktor_prima("60"), ErrorTipeData)


class TestTransposeMatriks(unittest.TestCase):
    """Transpose matriks (baris menjadi kolom)."""

    def test_transpose(self):
        self.assertEqual(transpose_matriks([[1, 2], [3, 4]]), [[1, 3], [2, 4]])

    def test_transpose_persegi_panjang(self):
        self.assertEqual(
            transpose_matriks([[1, 2, 3], [4, 5, 6]]),
            [[1, 4], [2, 5], [3, 6]],
        )

    def test_bukan_list(self):
        self.assertIsInstance(transpose_matriks("matriks"), ErrorTipeData)


class TestEulerPi(unittest.TestCase):
    """Fungsi totient Euler: banyak bilangan <= n yang koprima dengan n."""

    def test_euler_pi(self):
        self.assertEqual(euler_pi(1), 1.0)
        self.assertEqual(euler_pi(9), 6.0)
        self.assertEqual(euler_pi(10), 4.0)

    def test_euler_pi_nol_dan_negatif(self):
        self.assertIsInstance(euler_pi(0), Error)
        self.assertIsInstance(euler_pi(-5), Error)

    def test_euler_pi_tipe_data_salah(self):
        self.assertIsInstance(euler_pi("9"), ErrorTipeData)


class TestDistribusiBinomial(unittest.TestCase):
    """Peluang k keberhasilan dari n percobaan dengan peluang p."""

    def test_distribusi_binomial(self):
        # 2 keberhasilan dari 3 percobaan, p = 0.5 -> 3 x 0.125 = 0.375
        self.assertTrue(math.isclose(distribusi_binomial(2, 3, 0.5), 0.375))

    def test_keberhasilan_melebihi_percobaan(self):
        hasil = distribusi_binomial(4, 3, 0.5)
        self.assertIsInstance(hasil, Exception)


class TestIntegralDanTurunan(unittest.TestCase):
    """Integral tentu (aturan trapesium) dan turunan numerik."""

    def test_integral(self):
        # integral x dari 0 sampai 2 adalah 2
        self.assertEqual(integral(lambda x: x, 0, 2, iterasi=100), 2)

    def test_integral_tipe_data_salah(self):
        self.assertIsInstance(integral(lambda x: x, "0", 2), ErrorTipeData)

    def test_turunan(self):
        # turunan x^2 di x = 3 adalah 6
        self.assertTrue(math.isclose(turunan(lambda x: x**2, 3), 6.0, abs_tol=0.01))

    def test_turunan_tipe_data_salah(self):
        self.assertIsInstance(turunan(lambda x: x**2, "3"), ErrorTipeData)


class TestHitungJumlahDeret(unittest.TestCase):
    """Jumlah deret aritmatika S_n = n/2 * (2a + (n - 1)b)."""

    def test_hitung_jumlah_deret(self):
        # deret: 1, 3, 5, 7, 9 -> jumlah 25
        self.assertEqual(hitung_jumlah_deret(5, 1, 2), 25.0)
        self.assertEqual(hitung_jumlah_deret(4, 1.5, 0.5), 9.0)
        self.assertEqual(hitung_jumlah_deret(0, 1, 2), 0.0)

    def test_tipe_data_salah(self):
        self.assertIsInstance(hitung_jumlah_deret("5", 1, 2), ErrorTipeData)
        self.assertIsInstance(hitung_jumlah_deret(5, "1", 2), ErrorTipeData)
        self.assertIsInstance(hitung_jumlah_deret(5, 1, "2"), ErrorTipeData)


if __name__ == "__main__":
    unittest.main()
