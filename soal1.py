def isKabisat(tahun):
    """
    Menentukan apakah suatu tahun adalah kabisat.
    Input: int (tahun)
    Output: bool (True/False)
    """
    if (tahun % 4 == 0 and tahun % 100 != 0) or (tahun % 400 == 0):
        return True
    else:
        return False

# Pengujian Fungsi
tahun_test = [2020, 2021, 1900, 2000]
for t in tahun_test:
    print(f"Apakah {t} tahun kabisat? {isKabisat(t)}")