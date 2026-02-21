# # voice.py
# import speech_recognition as sr
# import pyttsx3

# engine = pyttsx3.init()

# def speak(text: str):
#     engine.say(text)
#     engine.runAndWait()

# def listen() -> str:
#     r = sr.Recognizer()
#     with sr.Microphone() as source:
#         print("Listening...")
#         audio = r.listen(source)
#     try:
#         text = r.recognize_google(audio)
#         print("You said:", text)
#         return text
#     except:
#         return ""