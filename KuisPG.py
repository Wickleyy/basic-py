quiz = {
    "Apa ibu kota Indonesia?": "Jakarta",
    "Berapa hasil 5 x 6?": "30",
    "Siapa penemu lampu pijar?": "Edison"
}

score = 0

for pertanyaan, jawaban in quiz.items():
    jawaban_user = input(pertanyaan + " ")
    if jawaban_user.lower() == jawaban.lower():
        print("Benar!")
        score += 1
    else:
        print(f"Salah. Jawaban yang benar adalah {jawaban}")

print(f"Skor akhir Anda: {score}/{len(quiz)}")
