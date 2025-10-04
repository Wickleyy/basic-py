kalimat = input("Masukkan sebuah kalimat: ")
kata = kalimat.split()
jumlah_kata = len(kata)
panjang_rata_rata = sum(len(k) for k in kata) / jumlah_kata

print(f"Jumlah kata: {jumlah_kata}")
print(f"Panjang rata-rata kata: {panjang_rata_rata:.2f} karakter")
