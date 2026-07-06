import customtkinter as ctk
import webbrowser


class LogsPage(ctk.CTkFrame):

    def __init__(self, master):

        super().__init__(master)
        self.pack(fill="both", expand=True)

       
        title = ctk.CTkLabel(
            self,
            text="Execution Logs",
            font=("Segoe UI", 28, "bold")
        )
        title.pack(pady=(20, 10))

        subtitle = ctk.CTkLabel(
            self,
            text="Live automation output",
            font=("Segoe UI", 14)
        )
        subtitle.pack(pady=(0, 20))

       
        container = ctk.CTkFrame(self, corner_radius=12)
        container.pack(fill="both", expand=True, padx=40, pady=20)

        container.grid_rowconfigure(0, weight=3)  # logs
        container.grid_rowconfigure(1, weight=1)  # links
        container.grid_columnconfigure(0, weight=1)

        
        self.text = ctk.CTkTextbox(
            container,
            font=("Consolas", 13),
            corner_radius=10
        )
        self.text.grid(row=0, column=0, sticky="nsew", padx=10, pady=(10, 5))

        
        self.links_container = ctk.CTkScrollableFrame(container)
        self.links_container.grid(row=1, column=0, sticky="nsew", padx=10, pady=(5, 10))

        # Optional label
        ctk.CTkLabel(
            self.links_container,
            text="Created Tickets",
            font=("Segoe UI", 14, "bold")
        ).pack(anchor="w", pady=(0, 5))

    def log(self, message):

        self.text.insert("end", message + "\n")
        self.text.see("end")

 
    def add_ticket_link(self, ticket):

        url = ticket  # already full URL

        link = ctk.CTkLabel(
            self.links_container,
            text=url,
            text_color="#1f6aa5",
            cursor="hand2",
            font=("Segoe UI", 13, "underline")
        )

        link.pack(anchor="w", pady=2)

        # Click
        link.bind("<Button-1>", lambda e, u=url: webbrowser.open(u))

        # Hover effect
        def on_enter(e):
            link.configure(text_color="#144870")

        def on_leave(e):
            link.configure(text_color="#1f6aa5")

        link.bind("<Enter>", on_enter)
        link.bind("<Leave>", on_leave)