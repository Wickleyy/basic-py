import pyttsx3

engine = pyttsx3.init()
voices = engine.getProperty('voices')

bahasa_indonesia_voice = None
for voice in voices:
    if "indonesian" in voice.name.lower() or "id" in voice.id.lower():
        bahasa_indonesia_voice = voice.id
        break

if bahasa_indonesia_voice:
    engine.setProperty('voice', bahasa_indonesia_voice)
else:
    print("Peringatan: Suara bahasa Indonesia tidak ditemukan. Menggunakan suara default.")

def speak(text):
    engine.say(text)
    engine.runAndWait()

def hitung_jumlah(angka):
    total = sum(range(1, angka + 1))
    return total

try:
    angka = int(input("Masukkan angka batas hitungan: "))
    if angka <= 0:
        raise ValueError("Masukkan angka positif.")

    hasil = hitung_jumlah(angka)
    hasil_text = f"Hasil penjumlahan dari 1 hingga {angka} adalah {hasil}."
    print(hasil_text)
    speak(hasil_text)

except ValueError as e:
    print("Input tidak valid. Masukkan angka bulat positif.")
    speak("Input tidak valid. Masukkan angka bulat positif.")
