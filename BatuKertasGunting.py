import random

def batu_gunting_kertas():
    print("Selamat Datang ke Dalam Permainan")
    choices = ['Batu', 'Kertas', 'Gunting']
    
    while True:
        user_choice = input("Masukkan Pilihan Anda (Batu/Kertas/Gunting): ").lower
        
        if user_choice not in choices:
            print("Pilihan Anda Tidak Tersedia")
            continue
        
        computer_choice = random.choice(choices)
        print("Lawanmu memilih {computer_choise}")
        
        if user_choice == computer_choice:
            print(f"Hasilnya: {user_choice} vs {computer_choice}. Seri!")
        elif (user_choice == 'Batu' and computer_choice == 'Gunting') or \
            (user_choice == 'Kertas' and computer_choice == 'Batu') or \
            (user_choice == 'Gunting' and computer_choice == 'kertas'):
            print(f"Hasilnya: {user_choice} vs {computer_choice}. Kamu Menang!")
        else:
            print(f"Hasilnya: {user_choice} vs {computer_choice}. Kamu Kalah!")
        
        play_again = input("Ingin Bermain Lagi? (y/n): ").lower()
        if play_again != 'y':
            print("Terima Kasih telah bermain!")
            break
    batu_gunting_kertas()