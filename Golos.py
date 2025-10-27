import customtkinter as ctk
from tkinter import messagebox

# Настройка темы
ctk.set_appearance_mode("dark")  # темная тема
ctk.set_default_color_theme("blue")  # можно "dark-blue" или "green"

class VoiceAssistantApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Голосовой Компаньон")
        self.geometry("400x300")
        self.resizable(False, False)

        # Заголовок
        self.label = ctk.CTkLabel(self, text="Голосовой помощник", font=ctk.CTkFont(size=20, weight="bold"))
        self.label.pack(pady=(30, 10))

        # Круглая кнопка с иконкой микрофона
        self.mic_button = ctk.CTkButton(self, text="", width=100, height=100, corner_radius=50,
                                        fg_color="#7289da", hover_color="#5b6eae",
                                        command=self.on_mic_click)
        self.mic_button.pack(pady=20)

        # Добавим символ микрофона (Unicode 🎤)
        self.mic_label = ctk.CTkLabel(self.mic_button, text="🎤", font=ctk.CTkFont(size=40))
        self.mic_label.place(relx=0.5, rely=0.5, anchor="center")

        # Кнопка выхода
        self.exit_button = ctk.CTkButton(self, text="Выход", width=100, command=self.destroy)
        self.exit_button.pack(pady=20)

    def on_mic_click(self):
        messagebox.showinfo("Микрофон", "Голосовая функция ещё не подключена")

if __name__ == "__main__":
    app = VoiceAssistantApp()
    app.mainloop()
