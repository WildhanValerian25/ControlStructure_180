n = int(input("Masukkan nilai n untuk batas deret fibonacci:"))

a, b = 0, 1
while a < n:
    print(a, end= " ")
    a, b = b, a + b 