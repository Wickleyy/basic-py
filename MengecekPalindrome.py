def cek_palindrome(teks):
    teks = teks.replace(" ", "").lower()
    return teks == teks[::-1]

kata = input("Masukkan kata atau kalimat: ")
print("Palindrome" if cek_palindrome(kata) else "Bukan palindrome")
