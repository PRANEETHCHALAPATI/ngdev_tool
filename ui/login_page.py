import customtkinter as ctk


class LoginPage(ctk.CTkFrame):

    def __init__(self, master, callback):

        super().__init__(master)
        self.pack(fill="both", expand=True)

        # Background styling
        self.configure(fg_color="#0f172a")  # dark blue

        # Center container (card)
        card = ctk.CTkFrame(
            self,
            width=420,
            height=420,
            corner_radius=20,
            fg_color="#1e293b"  # slightly lighter
        )
        card.place(relx=0.5, rely=0.5, anchor="center")

        # Title
        title = ctk.CTkLabel(
            card,
            text="NGDEV Automation",
            font=("Segoe UI", 28, "bold"),
            text_color="#38BDF8"
        )
        title.pack(pady=(30, 10))

        # Subtitle
        subtitle = ctk.CTkLabel(
            card,
            text="Jenkins Authentication",
            font=("Segoe UI", 14),
            text_color="#94A3B8"
        )
        subtitle.pack(pady=(0, 20))

        # Username
        self.user = ctk.CTkEntry(
            card,
            placeholder_text="Jenkins Username",
            height=40,
            corner_radius=10
        )
        self.user.pack(pady=10, padx=40, fill="x")

        # Token
        self.token = ctk.CTkEntry(
            card,
            placeholder_text="Jenkins Token",
            height=40,
            corner_radius=10,
            show="*"   # hide token
        )
        self.token.pack(pady=10, padx=40, fill="x")

        # # Assignee
        # self.assignee = ctk.CTkEntry(
        #     card,
        #     placeholder_text="Jira Assignee",
        #     height=40,
        #     corner_radius=10
        # )
        # self.assignee.pack(pady=10, padx=40, fill="x")

        # Button
        btn = ctk.CTkButton(
            card,
            text="Proceed",
            height=40,
            corner_radius=10,
            fg_color="#22c55e",
            hover_color="#16a34a",
            command=lambda: callback(
                self.user.get(),
                self.token.get()
            )
        )
        btn.pack(pady=30, padx=40, fill="x")