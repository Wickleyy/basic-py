import pyttsx3
import time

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

def timer_with_voice(count):
    for i in range(count, 0, -1):
        print(f"{i} detik")
        speak(f"{i} detik")
        time.sleep(1)
    print("Waktu habis!")
    speak("Waktu habis!")

try:
    angka = int(input("Masukkan waktu hitungan mundur dalam detik: "))
    if angka <= 0:
        raise ValueError("Masukkan angka positif.")

    timer_with_voice(angka)

except ValueError as e:
    print("Input tidak valid. Masukkan angka bulat positif.")
    speak("Input tidak valid. Masukkan angka bulat positif.")
