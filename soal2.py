def fibonacci_func(n):
    if n <= 1:
        return n
    else:
       
        return fibonacci_func(n-1) + fibonacci_func(n-2)


def fibonacci_proc(n):
    a, b = 0, 1
    hasil_deret = []
    
    for i in range(n):
        hasil_deret.append(str(a))
       
        a, b = b, a + b
    
  
    print(f"Barisan Fibonacci (1 hingga {n}): " + ", ".join(hasil_deret))


n_input = 7

angka_ke_n = fibonacci_func(n_input)
print(f"Angka Fibonacci ke-{n_input} adalah: {angka_ke_n}")
fibonacci_proc(n_input)