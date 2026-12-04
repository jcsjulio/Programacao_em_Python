import json
import os
import customtkinter

SETTINGS_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "settings.json")
DEFAULTS = {"name": "", "language": "English", "notifications": True, "autosave": 5,
            "appearance_mode": "System", "scaling": "100%"}


class App(customtkinter.CTk):
    def __init__(self):
        super().__init__()

        self.title("Settings")
        self.geometry("420x370")
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(0, weight=1)
        self.settings_file = SETTINGS_FILE

        self.tabview = customtkinter.CTkTabview(self, command=self.tab_changed)
        self.tabview.grid(row=0, column=0, columnspan=2, padx=20, pady=(10, 0), sticky="nsew")
        self.tabview.add("General")
        self.tabview.add("Appearance")
        self.tabview.add("About")

        # widgets in a tab are created with the tab as master
        general = self.tabview.tab("General")
        general.grid_columnconfigure(1, weight=1)
        customtkinter.CTkLabel(general, text="Name").grid(row=0, column=0, padx=10, pady=10, sticky="w")
        self.name_entry = customtkinter.CTkEntry(general)
        self.name_entry.grid(row=0, column=1, padx=10, pady=10, sticky="ew")
        customtkinter.CTkLabel(general, text="Language").grid(row=1, column=0, padx=10, pady=10, sticky="w")
        self.language_menu = customtkinter.CTkOptionMenu(general, values=["English", "Deutsch", "Español"])
        self.language_menu.grid(row=1, column=1, padx=10, pady=10, sticky="ew")
        self.notifications_switch = customtkinter.CTkSwitch(general, text="Notifications")
        self.notifications_switch.grid(row=2, column=0, columnspan=2, padx=10, pady=10, sticky="w")
        self.autosave_label = customtkinter.CTkLabel(general, text="")
        self.autosave_label.grid(row=3, column=0, columnspan=2, padx=10, pady=(10, 0), sticky="w")
        self.autosave_slider = customtkinter.CTkSlider(general, from_=1, to=30, number_of_steps=29,
                                                       command=self.show_autosave)
        self.autosave_slider.grid(row=4, column=0, columnspan=2, padx=10, pady=(5, 10), sticky="ew")

        appearance = self.tabview.tab("Appearance")
        appearance.grid_columnconfigure(0, weight=1)
        customtkinter.CTkLabel(appearance, text="Appearance mode").grid(row=0, column=0, padx=10, pady=(10, 0),
                                                                        sticky="w")
        self.mode_button = customtkinter.CTkSegmentedButton(appearance, values=["System", "Light", "Dark"],
                                                            command=customtkinter.set_appearance_mode)
        self.mode_button.grid(row=1, column=0, padx=10, pady=(5, 10), sticky="ew")
        customtkinter.CTkLabel(appearance, text="UI scaling").grid(row=2, column=0, padx=10, pady=(10, 0), sticky="w")
        self.scaling_menu = customtkinter.CTkOptionMenu(appearance, values=["80%", "90%", "100%", "110%", "125%"],
                                                        command=self.change_scaling)
        self.scaling_menu.grid(row=3, column=0, padx=10, pady=(5, 10), sticky="ew")

        about = self.tabview.tab("About")
        about.grid_columnconfigure(0, weight=1)
        self.app_label = customtkinter.CTkLabel(about, text="Notes App",
                                                font=customtkinter.CTkFont(size=20, weight="bold"))
        self.app_label.grid(row=0, column=0, padx=10, pady=(20, 5))
        self.version_label = customtkinter.CTkLabel(about, text=f"Version 2.1\nCustomTkinter {customtkinter.__version__}")
        self.version_label.grid(row=1, column=0, padx=10, pady=5)

        self.status_label = customtkinter.CTkLabel(self, text="", text_color="gray50")
        self.status_label.grid(row=1, column=0, padx=20, pady=(10, 20), sticky="w")
        self.save_button = customtkinter.CTkButton(self, text="Save", width=100, command=self.save_settings)
        self.save_button.grid(row=1, column=1, padx=20, pady=(10, 20), sticky="e")

        self.load_settings()

    def tab_changed(self):
        # the command of the tabview gets no arguments, get() returns the selected tab
        self.status_label.configure(text=f"{self.tabview.get()} settings")

    def show_autosave(self, value):
        self.autosave_label.configure(text=f"Save every {int(value)} minutes")

    def change_scaling(self, value):
        customtkinter.set_widget_scaling(int(value.replace("%", "")) / 100)

    def load_settings(self):
        settings = dict(DEFAULTS)
        if os.path.exists(self.settings_file):
            with open(self.settings_file, encoding="utf-8") as file:
                settings.update(json.load(file))

        self.name_entry.delete(0, "end")
        self.name_entry.insert(0, settings["name"])
        self.language_menu.set(settings["language"])
        self.notifications_switch.set(settings["notifications"])
        self.autosave_slider.set(settings["autosave"])
        self.show_autosave(settings["autosave"])
        self.mode_button.set(settings["appearance_mode"])
        customtkinter.set_appearance_mode(settings["appearance_mode"])
        self.scaling_menu.set(settings["scaling"])
        self.change_scaling(settings["scaling"])

    def save_settings(self):
        settings = {
            "name": self.name_entry.get(),
            "language": self.language_menu.get(),
            "notifications": bool(self.notifications_switch.get()),
            "autosave": int(self.autosave_slider.get()),
            "appearance_mode": self.mode_button.get(),
            "scaling": self.scaling_menu.get(),
        }
        with open(self.settings_file, "w", encoding="utf-8") as file:
            json.dump(settings, file, indent=2)
        self.status_label.configure(text="Settings saved")


app = App()
app.mainloop()