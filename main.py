# main.py
import customtkinter as ctk
from agent import process_command
from config import APP_NAME

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

class ShadowJarvisApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title(APP_NAME)
        self.geometry("700x500")

        self.chat_box = ctk.CTkTextbox(self, width=650, height=350)
        self.chat_box.pack(pady=10)
        self.chat_box.insert("end", "ShadowJarvis Activated...\nType your command below.\n\n")

        self.entry = ctk.CTkEntry(self, width=500)
        self.entry.pack(side="left", padx=10, pady=10)

        self.send_btn = ctk.CTkButton(self, text="Send", command=self.send_command)
        self.send_btn.pack(side="left", padx=10)

    def send_command(self):
        user_text = self.entry.get()
        if not user_text.strip():
            return

        self.chat_box.insert("end", f"You: {user_text}\n")
        response = process_command(user_text)
        self.chat_box.insert("end", f"Jarvis: {response}\n\n")

        self.entry.delete(0, "end")

if __name__ == "__main__":
    app = ShadowJarvisApp()
    app.mainloop()