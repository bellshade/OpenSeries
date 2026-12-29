import numpy as np
from typing import Union
from OpenSeries.util import error as error


def entropy(
    label: list[int], base: int
) -> Union[float, int, error.Error, error.ErrorTipeData]:
    """
    fungsi menghitung entropy dari suatu fitur pada suatu dataset

    Parameter:
        label (list (int)): label fitur yang akan di hitung entropynya
        base (int): label dari entropy

    Return:
        (float, int): hasil dari kalkulasi dari entropy
        error.ErrorTipeData: error jika tipe data salah
        error.Error: jika nilai label yang diberikan kosong
    """
    # jika tipe data dari label bukan list
    if not isinstance(label, (list)):
        return error.ErrorTipeData(["list"])
    # jika nilai di dalam list kosong
    if not label:
        return error.Error("label tidak boleh kosong")
    # jika nilai di dalam list itu tidak int
    if not all(isinstance(cek_nilai, int) for cek_nilai in label):
        return error.ErrorTipeData(["int"])
    # base logaritma harus positif dan tidak sama dengan 1
    # (base=None memakai logaritma natural)
    if base is not None:
        if isinstance(base, bool) or not isinstance(base, (int, float)):
            return error.ErrorTipeData(["int"])
        if base <= 0 or base == 1:
            return error.Error("base harus lebih besar dari 0 dan tidak sama dengan 1")
    _, count = np.unique(label, return_counts=True)
    probabilitas = count / len(label)
    probabilitas[probabilitas == 0] = 1

    log = np.log(probabilitas) if base is None else np.log(probabilitas) / np.log(base)
    return np.sum(abs(probabilitas * log))


def standar_deviasi(
    vektor: np.ndarray,
) -> Union[float, error.Error, error.ErrorTipeData]:
    """
    fungsi untuk mengukur penyebaran data terhadap nilai rata-ratanya

    Parameter:
        vektor (np.array)

    Return:
        (float): hasil dari kalkulasi standar deviasi
        error.ErrorTipeData: error jika tipe data salah
        error.Error: jika vektor yang diberikan kosong
    """
    # cek parameter vektor jika tidak bertipe data np.ndarray
    if not isinstance(vektor, np.ndarray):
        return error.ErrorTipeData(["numpy array"])
    # cek jika nilai vektor adalah 0
    if len(vektor) == 0:
        return error.Error("vektor tidak boleh kosong")

    mean_value = np.mean(vektor)
    squared_diff = np.square(vektor - mean_value)
    variansi = np.mean(squared_diff)
    std_deviasi = np.sqrt(variansi)
    return std_deviasi
