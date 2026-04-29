def get_fibonacci(n):
    """
    Fungsi untuk mengembalikan suku ke-n dari deret Fibonacci.
    Input: n (posisi suku)
    Output: int (nilai suku ke-n)
    """
    if n <= 0:
        return 0
    elif n == 1:
        return 1
    
    # Inisialisasi dua suku pertama
    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b

def print_barisan_fibonacci(n):
    """
    Prosedur untuk mencetak barisan Fibonacci dari suku ke-1 hingga ke-n.
    """
    barisan = []
    for i in range(1, n + 1):
        barisan.append(str(get_fibonacci(i)))
    
    print(f"Barisan Fibonacci hingga suku ke-{n}:")
    print(", ".join(barisan))

# Pengujian Fungsi dan Prosedur
n_input = 10

# Memanggil Fungsi (Suku ke-n)
suku_ke_n = get_fibonacci(n_input)
print(f"Suku Fibonacci ke-{n_input} adalah: {suku_ke_n}")

# Memanggil Prosedur (Cetak Barisan)
print_barisan_fibonacci(n_input)