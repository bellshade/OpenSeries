"""Testing untuk modul OpenSeries.statistika.

Modul statistika sebelumnya belum punya file testing, padahal
matematika, fisika, dan bilangan_istimewa sudah punya. Fungsi-fungsi
OpenSeries mengembalikan objek Error/ErrorTipeData untuk input yang
salah, bukan melempar exception, jadi yang dicek adalah tipe hasil
kembaliannya.
"""

import math
import unittest

import numpy as np

from OpenSeries.statistika import entropy, standar_deviasi
from OpenSeries.util.error import Error, ErrorTipeData


class TestEntropy(unittest.TestCase):
    def test_dua_kelas_seimbang_base_2(self):
        self.assertTrue(math.isclose(entropy([1, 1, 2, 2], base=2), 1.0))

    def test_satu_kelas_entropi_nol(self):
        self.assertTrue(math.isclose(entropy([1, 1, 1], base=2), 0.0))

    def test_base_none_logaritma_natural(self):
        hasil = entropy([1, 1, 2, 2], base=None)
        self.assertTrue(math.isclose(hasil, math.log(2)))

    def test_label_kosong(self):
        self.assertIsInstance(entropy([], base=2), Error)

    def test_label_bukan_list(self):
        self.assertIsInstance(entropy("1122", base=2), ErrorTipeData)

    def test_base_tidak_valid(self):
        # base 1 membagi dengan log(1) = 0, base <= 0 menghasilkan nan
        for base in (1, 0, -2):
            self.assertIsInstance(entropy([1, 2], base=base), Error)

    def test_base_bukan_angka(self):
        self.assertIsInstance(entropy([1, 2], base="2"), ErrorTipeData)
        self.assertIsInstance(entropy([1, 2], base=True), ErrorTipeData)


class TestStandarDeviasi(unittest.TestCase):
    def test_nilai_benar(self):
        hasil = standar_deviasi(np.array([1, 2, 3, 4, 5]))
        self.assertTrue(math.isclose(hasil, math.sqrt(2)))

    def test_vektor_kosong(self):
        self.assertIsInstance(standar_deviasi(np.array([])), Error)

    def test_bukan_numpy_array(self):
        self.assertIsInstance(standar_deviasi([1, 2, 3]), ErrorTipeData)


if __name__ == "__main__":
    unittest.main()
