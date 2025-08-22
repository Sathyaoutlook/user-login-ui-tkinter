import tkinter as tk

# ---------- App ----------
class LoginApp(tk.Tk):
    def __init__(self):
        super().__init__()

        # Window basics
        self.title("Sample Login")
        self.geometry("420x300")           # fixed size
        self.resizable(False, False)
        try:
            # Replace with your icon path (e.g., "app.ico"). Wrapped in try so it still runs if missing.
            self.iconbitmap("app.ico")
        except Exception:
            pass

        # Frames
        self.form_frame = tk.Frame(self, padx=24, pady=20)
        self.success_frame = tk.Frame(self, padx=24, pady=20)

        # Build UI
        self._build_form()
        self._build_success()

        # Start with form
        self._show_form()

        # Enter key triggers login
        self.bind("<Return>", lambda e: self.login())

    # ---------- UI builders ----------
    def _build_form(self):
        title = tk.Label(self.form_frame, text="Please log in", font=("Arial", 16, "bold"))
        title.pack(pady=(0, 10))

        # Username
        user_lbl = tk.Label(self.form_frame, text="Username", anchor="w", font=("Arial", 11))
        user_lbl.pack(fill="x")
        self.user_entry = tk.Entry(self.form_frame, width=32, font=("Arial", 11))
        self.user_entry.pack(pady=(0, 10))

        # Password
        pass_lbl = tk.Label(self.form_frame, text="Password", anchor="w", font=("Arial", 11))
        pass_lbl.pack(fill="x")
        self.pass_entry = tk.Entry(self.form_frame, width=32, show="•", font=("Arial", 11))
        self.pass_entry.pack(pady=(0, 10))

        # Validation / status message
        self.msg_lbl = tk.Label(self.form_frame, text="", fg="#b91c1c", font=("Arial", 10))
        self.msg_lbl.pack(pady=(2, 8))

        # Buttons (grouped inside a small frame)
        btns = tk.Frame(self.form_frame)
        btns.pack(pady=4)
        login_btn = tk.Button(btns, text="Login", width=12, command=self.login)
        clear_btn = tk.Button(btns, text="Clear", width=12, command=self.clear)
        login_btn.pack(side="left", padx=6)
        clear_btn.pack(side="left", padx=6)

    def _build_success(self):
        self.welcome_lbl = tk.Label(self.success_frame, text="", font=("Arial", 16, "bold"), fg="#14532d")
        self.welcome_lbl.pack(pady=(0, 12))

        info = tk.Label(
            self.success_frame,
            text="Login successful. Welcome to the application!",
            font=("Arial", 11)
        )
        info.pack(pady=(0, 16))

        back_btn = tk.Button(self.success_frame, text="Log out", width=12, command=self._show_form)
        back_btn.pack()

    # ---------- Actions ----------
    def login(self):
        username = self.user_entry.get().strip()
        password = self.pass_entry.get().strip()

        if not username and not password:
            self._show_message("Please enter a username and password.")
            return
        if not username:
            self._show_message("Username cannot be empty.")
            return
        if not password:
            self._show_message("Password cannot be empty.")
            return

        # Simulated success: non-empty credentials
        self._show_success(username)

    def clear(self):
        self.user_entry.delete(0, tk.END)
        self.pass_entry.delete(0, tk.END)
        self._show_message("")
        self.user_entry.focus_set()

    # ---------- Helpers ----------
    def _show_message(self, text):
        self.msg_lbl.config(text=text)

    def _show_form(self):
        # reset fields each time
        self.clear()
        self.success_frame.pack_forget()
        self.form_frame.pack(expand=True)   # vertical pack layout as required
        self.user_entry.focus_set()

    def _show_success(self, username):
        self.form_frame.pack_forget()
        self.welcome_lbl.config(text=f"Welcome, {username}!")
        self.success_frame.pack(expand=True)

# ---------- Run ----------
if __name__ == "__main__":
    app = LoginApp()
    app.mainloop()
