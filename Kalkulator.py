while True:
    print("1. Penjumlahan\n" 
        "2. Pengurangan\n"
        "3. Perkalian\n"
        "4. Pembagian\n"
        "5. Keluar\n")

    pilih = int(input("Pilih menu: "))

    if pilih == 5:
        print("Keluar dari program.")
        break
    elif pilih < 1 or pilih > 5:
        print("Inputan tidak ada.")
    else:
        a = int(input("Masukkan angka pertama: "))
        b = int(input("Masukkan angka kedua: "))

        if pilih == 1:
            hasil = a + b
            print("Hasil penjumlahan: ", hasil)
        elif pilih == 2:
            hasil = a - b
            print("Hasil pengurangan: ", hasil)
        elif pilih == 3:
            hasil = a * b
            print("Hasil perkalian: ", hasil)
        elif pilih == 4:
            if b == 0:
                print("Pembagian dengan nol tidak diperbolehkan.")
            else:
                hasil = a / b
                print("Hasil pembagian: ", hasil)
