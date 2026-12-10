import customtkinter as ctk
from automation import Chatbot

# Set overall appearance ("System", "Dark", or "Light") and color theme ("blue", "green", "dark-blue")
ctk.set_appearance_mode("Light")
ctk.set_default_color_theme("blue")


class MyInterface:
    def __init__(self):
        self.bot = Chatbot()

        self.root = ctk.CTk()
        self.root.title('RoboX Assisty ChatBot')
        self.root.geometry('400x480')
        self.root.resizable(False, False)
        # self.root.iconbitmap('logo.ico') # Uncomment when icon path is ready

        self.placeholder = "Enter your query here..."

        # Header title
        self.header = ctk.CTkLabel(
            self.root,
            text="AI Assistant",
            font=ctk.CTkFont(size=20, weight="bold")
        )

        self.root.iconbitmap('logo.ico')

        # Query input box with rounded corners & clean border
        self.text = ctk.CTkTextbox(
            self.root,
            height=100,
            width=340,
            corner_radius=10,
            border_width=2,
            border_color="#D0D0D0",
            font=ctk.CTkFont(size=13),
            text_color="gray"
        )

        # Modern rounded submit button
        self.submit = ctk.CTkButton(
            self.root,
            text="Submit Query",
            height=38,
            width=340,
            corner_radius=8,
            font=ctk.CTkFont(size=14, weight="bold"),
            command=self.get_answer
        )

        # Scrollable read-only box for the chatbot's answer
        self.answer = ctk.CTkTextbox(
            self.root,
            height=180,
            width=340,
            corner_radius=10,
            fg_color="#F4F4F6",
            border_width=1,
            border_color="#E0E0E0",
            font=ctk.CTkFont(size=13),
            wrap="word",
            state="disabled"  # Read-only by default
        )

        self.add_components()
        self.root.mainloop()

    def add_components(self):
        self.header.pack(pady=(20, 10))

        self.text.pack(pady=10, padx=20)
        self.text.insert("1.0", self.placeholder)
        self.text.bind("<FocusIn>", self.clear_placeholder)
        self.text.bind("<FocusOut>", self.add_placeholder)

        self.submit.pack(pady=10, padx=20)

        self.answer.pack(pady=(10, 20), padx=20)
        self._set_answer_text("Your answer will appear here...", color="gray")

    def clear_placeholder(self, event):
        if self.text.get("1.0", "end-1c") == self.placeholder:
            self.text.delete("1.0", "end")
            self.text.configure(text_color=("black", "white"))

    def add_placeholder(self, event):
        if not self.text.get("1.0", "end-1c").strip():
            self.text.delete("1.0", "end")
            self.text.configure(text_color="gray")
            self.text.insert("1.0", self.placeholder)

    def _set_answer_text(self, message, color="black"):
        # Helper to update the read-only answer box cleanly
        self.answer.configure(state="normal", text_color=color)
        self.answer.delete("1.0", "end")
        self.answer.insert("1.0", message)
        self.answer.configure(state="disabled")

    def get_answer(self):
        content = self.text.get("1.0", "end-1c").strip()
        if not content or content == self.placeholder:
            return

        # Force UI refresh before synchronous bot call
        self._set_answer_text("Thinking...", color="gray")
        self.root.update()

        self.bot.process_command(content)
        answer = self.bot.get_live_answer()

        self._set_answer_text(answer, color=("black", "white"))


if __name__ == '__main__':
    try:
        MyInterface()
    except Exception as e:
        print('An error occured')
        print(e)
