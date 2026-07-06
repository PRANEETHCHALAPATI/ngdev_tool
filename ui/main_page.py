import customtkinter as ctk

class MainPage(ctk.CTkFrame):

    def __init__(self, master, builds, catalogs, widgets, callback):

        super().__init__(master)
        self.pack(fill="both", expand=True)

        self.callback = callback

        self.build_vars = {}
        self.catalog_vars = {}
        self.widget_vars = {}


        self.grid_rowconfigure(1, weight=1)  
        self.grid_columnconfigure(0, weight=1)


        title = ctk.CTkLabel(
            self,
            text="NGDEV Ticket Generator",
            font=("Segoe UI", 30, "bold")
        )
        title.grid(row=0, column=0, pady=(10, 10))


        container = ctk.CTkFrame(self, corner_radius=15)
        container.grid(row=1, column=0, sticky="nsew", padx=10, pady=10)

        container.grid_columnconfigure(0, weight=8)  # Builds (60%)
        container.grid_columnconfigure(1, weight=2)  # Right (40%)
        container.grid_rowconfigure(0, weight=1)

  
        build_panel = ctk.CTkFrame(container, corner_radius=12)
        build_panel.grid(row=0, column=0, padx=10, pady=10, sticky="nsew")

        build_panel.grid_rowconfigure(1, weight=1)
        build_panel.grid_columnconfigure(0, weight=1)  
        build_panel.grid_columnconfigure(1, weight=0)  # scrollbar fixed

        ctk.CTkLabel(
            build_panel,
            text="Builds",
            font=("Segoe UI", 20, "bold")
        ).grid(row=0, column=0, columnspan=2, pady=10)

        canvas = ctk.CTkCanvas(build_panel, highlightthickness=0,bg="#CFCFCF")
        canvas.grid(row=1, column=0, sticky="nsew", padx=(0, 5))  

        scroll_y = ctk.CTkScrollbar(build_panel, orientation="vertical", command=canvas.yview)
        scroll_y.grid(row=1, column=1, sticky="ns")

        canvas.configure(yscrollcommand=scroll_y.set)

        inner_frame = ctk.CTkFrame(canvas,fg_color="transparent")  # removes white card look
        canvas.create_window((0, 0), window=inner_frame, anchor="nw")

        def update_scrollregion(event):
            canvas.configure(scrollregion=canvas.bbox("all"))

        inner_frame.bind("<Configure>", update_scrollregion)

        
        def _on_mousewheel(event):
            canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")

        canvas.bind_all("<MouseWheel>", _on_mousewheel)

        # Populate builds
        for build in builds:

            row = ctk.CTkFrame(inner_frame)
            row.pack(fill="x", padx=10, pady=6)

            var = ctk.BooleanVar()

            entry = ctk.CTkEntry(row, width=120)

            self.build_vars[build] = (var, entry)

            ctk.CTkCheckBox(
                row,
                text=build,
                variable=var,
                font=("Segoe UI", 13)
            ).pack(side="left", fill="x", expand=True, padx=5)

            entry.pack(side="right", padx=5)

        
        right_panel = ctk.CTkFrame(container, corner_radius=12)
        right_panel.grid(row=0, column=1, padx=10, pady=10, sticky="nsew")

        right_panel.grid_rowconfigure(0, weight=4)
        right_panel.grid_rowconfigure(1, weight=6)

        
        catalog_panel = ctk.CTkFrame(right_panel, corner_radius=12)
        catalog_panel.grid(row=0, column=0, padx=10, pady=10, sticky="nsew")

        ctk.CTkLabel(
          catalog_panel,
          text="Catalogs",
          font=("Segoe UI", 20, "bold")
        ).pack(pady=10)

        catalog_container = ctk.CTkFrame(catalog_panel)
        catalog_container.pack(fill="both", expand=True, padx=10, pady=5)

        # Grid wrap logic
        max_cols = 3

        for i, c in enumerate(catalogs):
            
            var = ctk.BooleanVar()
            self.catalog_vars[c] = var

            row = i // max_cols
            col = i % max_cols

            ctk.CTkCheckBox(
               catalog_container,
               text=c,
               variable=var,
               font=("Segoe UI", 13)
            ).grid(row=row, column=col, padx=10, pady=5, sticky="w")

        
        widget_panel = ctk.CTkFrame(right_panel, corner_radius=12)
        widget_panel.grid(row=1, column=0, padx=10, pady=10, sticky="nsew")

        ctk.CTkLabel(
            widget_panel,
            text="Widgets",
            font=("Segoe UI", 20, "bold")
        ).pack(pady=10)

        self.select_all_widgets = ctk.BooleanVar()

        def toggle_all_widgets():
             
             state = self.select_all_widgets.get()

             for var in self.widget_vars.values():
                  var.set(state) 
        def update_select_all():
            
            all_selected = all(v.get() for v in self.widget_vars.values())
            
            self.select_all_widgets.set(all_selected)

        ctk.CTkCheckBox( widget_panel, text="Select All", variable=self.select_all_widgets, command=toggle_all_widgets, font=("Segoe UI", 14, "bold")).pack(anchor="w", padx=20, pady=(0, 10))

        widget_container = ctk.CTkFrame(widget_panel)
        widget_container.pack(fill="both", expand=True, padx=10, pady=5)

        # Grid wrap logic
        max_cols = 2 

        for i, w in enumerate(widgets):
            
            var = ctk.BooleanVar()
            self.widget_vars[w] = var

            row = i // max_cols
            col = i % max_cols

            ctk.CTkCheckBox(
                widget_container,
                text=w,
                variable=var,
                command=update_select_all,
                font=("Segoe UI", 13)
            ).grid(row=row, column=col, padx=10, pady=5, sticky="w")
        
        self.attach_widgets_var = ctk.BooleanVar(value=True)
        
        button_container = ctk.CTkFrame(self, fg_color="transparent")
        button_container.grid(row=2, column=0, pady=10)
        
        button_container.grid_columnconfigure(0, weight=1)
        button_container.grid_columnconfigure(1, weight=1)



        attach_checkbox = ctk.CTkCheckBox(
        button_container,
        text="Attach widget files to Jira tickets",
        variable=self.attach_widgets_var,
        font=("Segoe UI", 14, "bold")
        )

        attach_checkbox.grid(row=0, column=0, padx=20, sticky="e")

        create_button = ctk.CTkButton(
            button_container,
            text="Create Jira Tickets",
            width=250,
            height=45,
            font=("Segoe UI", 16, "bold")
        )
        create_button.grid(row=0, column=1, padx=20, sticky="w")
        create_button.configure(command=self.submit) 

    def submit(self):

        builds = [
            (b, e.get())
            for b, (v, e) in self.build_vars.items()
            if v.get()
        ]

        catalogs = [c for c, v in self.catalog_vars.items() if v.get()]
        widgets = [w for w, v in self.widget_vars.items() if v.get()]

        attach_widgets = self.attach_widgets_var.get()

        self.callback(builds, catalogs, widgets, attach_widgets)