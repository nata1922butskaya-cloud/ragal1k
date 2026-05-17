class MainWindow(ctk):
    def __init__(self):
        self.btn = CTkButton(self, text='▶', command=self.toggle_show_menu, width=30)
        self.btn.place(x=0, y=0)

        #--- Основна область чату
        self.message_entry = CTkEntry(self, placeholder_text="Введіть повідомлення", height=40)
        self.message_entry.place(x=0, y=40)

        self.send_button = CTkButton(self, text = ">", width=50, height=40 )
        self.send_button.place(x=0, y=50)

        self.chat_field = CTkScrollbar(self)
        self.chat_field.place(x=0, y=100)

        self.adaptive_ui()

    # --- ЛОГІКА ПЕРЕМИКАННЯ МЕНЮ ---
    def toggle_show_menu(self):...

    # --- АНІМАЦІЯ ВІДКРИТТЯ/ЗАКРИТТЯ МЕНЮ ---
    def show_menu(self):...

    # --- АДАПТИВНЕ КОМПОНУВАННЯ ---
    def adaptive_ui(self):...

# --- ЗАПУСК ---
MainWindow().mainloop()
