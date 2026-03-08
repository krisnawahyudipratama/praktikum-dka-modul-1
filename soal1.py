def isKabisat(tahun):
       
    if (tahun % 400 == 0) or (tahun % 4 == 0 and tahun % 100 != 0):
        return True   
    else:
        return False  

tahun_uji = 2024
hasil = isKabisat(tahun_uji)

print(f"Apakah tahun {tahun_uji} kabisat? {hasil}")

print(f"Apakah tahun 2023 kabisat? {isKabisat(2023)}")