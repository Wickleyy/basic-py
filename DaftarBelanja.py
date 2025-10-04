belanja = []

while True:
    print("\n1. Tambah item\n2. Hapus item\n3. Tampilkan daftar\n4. Keluar")
    pilihan = input("Pilih: ")

    if pilihan == "1":
        item = input("Masukkan nama item: ")
        belanja.append(item)
    elif pilihan == "2":
        item = input("Masukkan nama item yang akan dihapus: ")
        if item in belanja:
            belanja.remove(item)
        else:
            print("Item tidak ditemukan.")
    elif pilihan == "3":
        print("Daftar belanja:", belanja)
    elif pilihan == "4":
        break
    else:
        print("Pilihan tidak valid.")
