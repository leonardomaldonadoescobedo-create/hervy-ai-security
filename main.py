import subprocess
import tkinter as tk
import edge_tts
import asyncio 
import os 

class Hervy:

    def __init__(self, name, voice, counter):
        self.name = name
        self.voice = voice
        self.counter = counter
        self.window =  tk.Tk()
        self.canvas = tk.Canvas(self.window, width=1440, height=820, bg="black", highlightthickness=0)
        self.canvas.pack()
        self.circule = self.canvas.create_oval(500, 190, 940, 630, outline="#FFFFFF", width=6)
        self.entry_text = tk.Entry(
            self.window, 
            width=30, 
            bg="#808080", 
            fg="#FFFFFF",
            insertbackground="#FFFFFF",
            font=("Arial", 14)
        )
        self.entry_text.pack(pady=15)

    async def _generate_audio(self, text, voice):
        try:
            comunication = edge_tts.Communicate(text, voice, rate="-5%", pitch="-4Hz")
            await comunication.save("voz_temp.mp3")
        except Exception as e:
            if self.counter == 1:
               print(f"Error with {e}")
            elif self.counter == 2:
                print(f"のエラー {e}")
            elif self.counter == 3:
                print(f"Error con {e}")

    def _speak(self, text, voice, color):
        try:
            print(text)
            self.canvas.itemconfig(self.circule, outline=color)
            self.window.update()
            asyncio.run(self._generate_audio(text, voice))
            subprocess.run(["afplay", "voz_temp.mp3"], check=True)
            os.remove("voz_temp.mp3")

        except Exception as e:
            if self.counter == 1:
                print(f"Error with {e}")
            elif self.counter == 2:
                print(f"のエラー {e}")
            elif self.counter == 3:
                print(f"Error con {e}")

    def speak_english(self):
        self.counter = 1
        message = (
            "Welcome home",
            "At your service, sir.",
        )

        try:
            for i in message:
                self._speak(i, "en-GB-RyanNeural", "#2542FF")
        except Exception as e:
            print(f"Error with {e}")

    def 英語_話す(self):
        self.counter = 2
        メッセージ = (
            "お帰りなさい。",
            "先生、お世話になっております。",
        )

        try:
            for よ in メッセージ:
                self._speak(よ, "ja-JP-KeitaNeural", "#912FEC")
        except Exception as e:
                print(f"のエラー {e}")

    def hablar_español(self):
        self.counter = 3
        mensaje = (
            "Bienvenido a casa.",
            "Señor estoy a sus ordenes.",
        )

        try:
            for i in mensaje:
                self._speak(i, "es-MX-JorgeNeural", "#00BFFF")
        except Exception as e:
            print(f"Error con {e}")

IA = Hervy("Señor", "Alex", 0)

IA.hablar_español()
IA.speak_english()
IA.英語_話す()
IA.window.mainloop()