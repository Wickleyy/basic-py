import time

input("Tekan Enter untuk mulai...")
mulai = time.time()
input("Tekan Enter lagi untuk berhenti...")
berhenti = time.time()

elapsed_time = berhenti - mulai
print(f"Waktu yang tercatat: {elapsed_time:.2f} detik")
