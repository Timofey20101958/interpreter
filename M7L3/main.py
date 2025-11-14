import sounddevice as sd
import numpy as np
import scipy.io.wavfile as wav
import speech_recognition as sr
from googletrans import Translator
import random
import time

duration = 3  # секунды записи
sample_rate = 44100

spisoc1 = ['яблоко','стол','класть','интерес','кнга']
spisoc2 = ['сложность','полицейский','бумага','рюгзак','приходить']
spisoc3 = ['кровь','становиться','лыжи','мясник','ночной кошмар']

print('Это игра"Говори правельно"')
dif = int(input('введите номер уровня сложности'))
print('Дальше тебе будут писаться солва, твоя задача правельно перевести и произнести это слово')
if dif == 1:
    word = random.choice(spisoc1)
elif dif == 2:
    word = random.choice(spisoc2)
elif dif == 3:
    word = random.choice(spisoc3)
print(word)
time.sleep(2) 

print("Говори...")
recording = sd.rec(
int(duration * sample_rate), # длительность записи в сэмплах
samplerate=sample_rate,      # частота дискретизации
channels=1,                  # 1 — это моно
dtype="int16")               # формат аудиоданных
sd.wait()  # ждём завершения записи

wav.write("output.wav", sample_rate, recording)
print("Запись завершена, проверяем правельность...")

recognizer = sr.Recognizer()
with sr.AudioFile("output.wav") as source:
    audio = recognizer.record(source)

    try:
        text = recognizer.recognize_google(audio, language="en-EN")
        print('Тебе нужно было сказать:', word)
        print("Ты сказал:", text)
        translator = Translator()
        translated = translator.translate(text, dest='ru')  # здесь 'en' — это английский
        #print(translated.text)
        if translated.text == word:
            print('Молодец, можешь переходить к следующему уровню')
        else:
            print('Неверно, возможно имеется ввиду другой перевод, попробуй ещё раз')

    except sr.UnknownValueError:             # - если Google не понял речь (шум, молчание)
        print("Не удалось распознать речь.")
    except sr.RequestError as e:             # - если нет интернета или API недоступен
        print(f"Ошибка сервиса: {e}")