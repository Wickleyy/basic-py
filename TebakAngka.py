import random

angka_rahasia = random.randint(1, 100)
tebakan = -1

print("Tebak angka antara 1 hingga 100")
while tebakan != angka_rahasia:
    tebakan = int(input("Masukkan tebakan Anda: "))
    if tebakan < angka_rahasia:
        print("Terlalu rendah!")
    elif tebakan > angka_rahasia:
        print("Terlalu tinggi!")
print("Selamat! Anda menebak dengan benar.")
