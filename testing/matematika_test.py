"""Testing untuk modul OpenSeries.matematika.

File ini menjawab issue #104 (Penambahan testing math): modul matematika
sebelumnya belum punya file testing, padahal fisika dan bilangan_istimewa
sudah punya. Setiap kelas di bawah menguji satu fungsi: nilai yang benar,
kasus tepi (nol, list kosong, nilai negatif), dan tipe data yang salah
(fungsi-fungsi OpenSeries mengembalikan objek ErrorTipeData, bukan
melempar exception, jadi yang dicek adalah tipe hasil kembaliannya).
"""

import math

from OpenSeries.matematika import (
    derajat_ke_radian,
    diameter_lingkaran,
    distribusi_binomial,
    euler_pi,
    faktorial,
    faktor_prima,
    fpb,
    gradian_ke_radian,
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


class TestKonversiSudut:
    """Konversi radian, derajat, dan gradian."""

    def test_radian_ke_derajat(self):
        assert math.isclose(radian_ke_derajat(math.pi), 180.0)
        assert radian_ke_derajat(0) == 0

    def test_derajat_ke_radian(self):
        assert math.isclose(derajat_ke_radian(180), math.pi)
        assert derajat_ke_radian(0) == 0

    def test_radian_ke_gradian(self):
        assert math.isclose(radian_ke_gradian(math.pi), 200.0)

    def test_gradian_ke_radian(self):
        assert math.isclose(gradian_ke_radian(200), math.pi)

    def test_tipe_data_salah(self):
        assert isinstance(radian_ke_derajat("180"), ErrorTipeData)
        assert isinstance(derajat_ke_radian("pi"), ErrorTipeData)


class TestLingkaran:
    """Luas, keliling, dan diameter lingkaran."""

    def test_luas_lingkaran(self):
        assert math.isclose(luas_lingkaran(1), math.pi)
        assert math.isclose(luas_lingkaran(7), math.pi * 49)

    def test_keliling_lingkaran(self):
        assert math.isclose(keliling_lingkaran(1), 2 * math.pi)

    def test_diameter_lingkaran(self):
        assert diameter_lingkaran(7) == 14
        assert diameter_lingkaran(0) == 0

    def test_tipe_data_salah(self):
        assert isinstance(luas_lingkaran("7"), ErrorTipeData)
        assert isinstance(keliling_lingkaran("7"), ErrorTipeData)
        assert isinstance(diameter_lingkaran("7"), ErrorTipeData)


class TestPersamaanKuadrat:
    """Akar persamaan kuadrat a*x^2 + b*x + c = 0."""

    def test_dua_akar_nyata(self):
        # x^2 - 5x + 6 = 0 punya akar 3 dan 2, fungsi mengembalikan akar pertama
        assert persamaan_kuadrat(1, -5, 6) == 3.0

    def test_akar_kembar(self):
        # x^2 - 4x + 4 = 0 punya akar kembar 2
        assert persamaan_kuadrat(1, -4, 4) == 2.0

    def test_tidak_ada_akar_nyata(self):
        # x^2 + 1 = 0 diskriminannya negatif
        assert isinstance(persamaan_kuadrat(1, 0, 1), Error)

    def test_tipe_data_salah(self):
        assert isinstance(persamaan_kuadrat("1", -5, 6), ErrorTipeData)


class TestRataRata:
    """Nilai rata-rata dari list bilangan."""

    def test_rata_rata_biasa(self):
        assert rata_rata([2, 4, 6]) == 4.0
        assert rata_rata([10]) == 10.0

    def test_list_kosong(self):
        assert isinstance(rata_rata([]), Error)

    def test_isi_bukan_angka(self):
        assert isinstance(rata_rata([1, "2", 3]), ErrorTipeData)

    def test_bukan_list(self):
        assert isinstance(rata_rata(10), ErrorTipeData)


class TestFaktorialPermutasiKombinasi:
    """Faktorial, permutasi, dan kombinasi."""

    def test_faktorial(self):
        assert faktorial(0) == 1
        assert faktorial(5) == 120

    def test_faktorial_negatif(self):
        assert isinstance(faktorial(-1), Error)

    def test_faktorial_tipe_data_salah(self):
        assert isinstance(faktorial(2.5), ErrorTipeData)

    def test_permutasi(self):
        # 5P2 = 5 x 4 = 20
        assert permutasi(5, 2) == 20.0

    def test_kombinasi(self):
        # 5C2 = 10
        assert kombinasi(5, 2) == 10.0

    def test_permutasi_kombinasi_tipe_data_salah(self):
        assert isinstance(permutasi("5", 2), ErrorTipeData)
        assert isinstance(kombinasi(5, "2"), ErrorTipeData)


class TestFpbDanFaktorPrima:
    """Faktor persekutuan terbesar dan faktorisasi prima."""

    def test_fpb(self):
        assert fpb(12, 18) == 6
        assert fpb(7, 5) == 1

    def test_fpb_tipe_data_salah(self):
        assert isinstance(fpb("12", 18), ErrorTipeData)

    def test_faktor_prima(self):
        assert faktor_prima(60) == [2, 2, 3, 5]
        assert faktor_prima(13) == [13]
        assert faktor_prima(1) == []

    def test_faktor_prima_negatif(self):
        assert isinstance(faktor_prima(-10), Error)

    def test_faktor_prima_tipe_data_salah(self):
        assert isinstance(faktor_prima("60"), ErrorTipeData)


class TestTransposeMatriks:
    """Transpose matriks (baris menjadi kolom)."""

    def test_transpose(self):
        assert transpose_matriks([[1, 2], [3, 4]]) == [[1, 3], [2, 4]]

    def test_transpose_persegi_panjang(self):
        assert transpose_matriks([[1, 2, 3], [4, 5, 6]]) == [[1, 4], [2, 5], [3, 6]]

    def test_bukan_list(self):
        assert isinstance(transpose_matriks("matriks"), ErrorTipeData)


class TestEulerPi:
    """Fungsi totient Euler: banyak bilangan <= n yang koprima dengan n."""

    def test_euler_pi(self):
        assert euler_pi(1) == 1.0
        assert euler_pi(9) == 6.0
        assert euler_pi(10) == 4.0

    def test_euler_pi_nol_dan_negatif(self):
        assert isinstance(euler_pi(0), Error)
        assert isinstance(euler_pi(-5), Error)

    def test_euler_pi_tipe_data_salah(self):
        assert isinstance(euler_pi("9"), ErrorTipeData)


class TestDistribusiBinomial:
    """Peluang k keberhasilan dari n percobaan dengan peluang p."""

    def test_distribusi_binomial(self):
        # 2 keberhasilan dari 3 percobaan, p = 0.5 -> 3 x 0.125 = 0.375
        assert math.isclose(distribusi_binomial(2, 3, 0.5), 0.375)

    def test_keberhasilan_melebihi_percobaan(self):
        hasil = distribusi_binomial(4, 3, 0.5)
        assert isinstance(hasil, Exception)


class TestIntegralDanTurunan:
    """Integral tentu (aturan trapesium) dan turunan numerik."""

    def test_integral(self):
        # integral x dari 0 sampai 2 adalah 2
        assert integral(lambda x: x, 0, 2, iterasi=100) == 2

    def test_integral_tipe_data_salah(self):
        assert isinstance(integral(lambda x: x, "0", 2), ErrorTipeData)

    def test_turunan(self):
        # turunan x^2 di x = 3 adalah 6
        assert math.isclose(turunan(lambda x: x**2, 3), 6.0, abs_tol=0.01)

    def test_turunan_tipe_data_salah(self):
        assert isinstance(turunan(lambda x: x**2, "3"), ErrorTipeData)
