#!/usr/bin/env python3
# coding: utf-8

"""
Atrasis Stats Client - Ultra Modern Edition
Author: Nicolas Grivelet
Objective: Display real-time Clash of Clans statistics for players and clans in a premium, elegant GUI.
"""

import json
import tkinter as tk
from tkinter import ttk
import requests


class AtrasisModernApp:
    def __init__(self):
        # Initialize Main window
        self.window = tk.Tk()
        self.window.geometry("1400x850")
        self.window.title("Atrasis of Statistics - Ultra Modern Edition")
        self.window.configure(bg="#0F172A")  # Slate-900 Dark Background

        # App variables
        self.server_list = ["ultimate", "original"]
        self.type_list = ["users", "clans"]
        self.save_server_name = ""
        self.save_type_name = ""
        self.page_history = None

        # Reusable header widget
        self.header_frame = tk.Frame(self.window, bg="#1E293B", height=85)
        self.header_frame.pack(fill=tk.X, side=tk.TOP)
        self.header_frame.pack_propagate(False)

        # Navigation back button
        self.back_button = self.create_modern_button(
            self.header_frame,
            "← Back",
            self.back,
            bg="#334155",
            hover_bg="#475569",
            font=("Segoe UI", 12, "bold"),
            padx=18,
            pady=8,
        )
        self.back_button.pack(side=tk.LEFT, padx=30, pady=20)
        self.back_button.pack_forget()

        # Title
        self.title_label = tk.Label(
            self.header_frame,
            text="ATRASIS STATS",
            bg="#1E293B",
            fg="#F8FAFC",
            font=("Segoe UI", 22, "bold"),
        )
        self.title_label.pack(side=tk.LEFT, padx=10, pady=20)

        # Main viewport content area
        self.main_container = tk.Frame(self.window, bg="#0F172A")
        self.main_container.pack(fill=tk.BOTH, expand=True, padx=40, pady=40)

        # Start loading flow
        self.main_menu()

    def create_modern_button(
        self, parent, text, command, bg="#1E293B", fg="#F8FAFC", hover_bg="#38BDF8", active_bg="#0284C7", font=("Segoe UI", 13, "bold"), width=None, height=None, padx=10, pady=10
    ):
        """Creates an elegant flat button with responsive hover effects."""
        btn = tk.Button(
            parent,
            text=text,
            command=command,
            bg=bg,
            fg=fg,
            activebackground=active_bg,
            activeforeground=fg,
            relief=tk.FLAT,
            font=font,
            bd=0,
            cursor="mouse",
            padx=padx,
            pady=pady,
        )
        if width:
            btn.config(width=width)
        if height:
            btn.config(height=height)

        def on_enter(e):
            btn.config(bg=hover_bg)

        def on_leave(e):
            btn.config(bg=bg)

        btn.bind("<Enter>", on_enter)
        btn.bind("<Leave>", on_leave)
        return btn

    def clear_container(self):
        """Removes previous screen elements within container viewport."""
        for widget in self.main_container.winfo_children():
            widget.destroy()

    def back(self):
        """Standard navigation tracking return callback."""
        if self.page_history:
            self.page_history()

    def main_menu(self):
        """Displays Hero entry screen."""
        self.page_history = None
        self.back_button.pack_forget()
        self.clear_container()

        hero_frame = tk.Frame(self.main_container, bg="#0F172A")
        hero_frame.pack(fill=tk.BOTH, expand=True)

        hero_label = tk.Label(
            hero_frame,
            text="Explore Clash of Clans Statistics",
            fg="#38BDF8",
            bg="#0F172A",
            font=("Segoe UI", 36, "bold"),
        )
        hero_label.pack(pady=(120, 10))

        sub_hero_label = tk.Label(
            hero_frame,
            text="Query real-time stats and discover top players & clans.",
            fg="#94A3B8",
            bg="#0F172A",
            font=("Segoe UI", 16),
        )
        sub_hero_label.pack(pady=(0, 60))

        explore_btn = self.create_modern_button(
            hero_frame,
            "Start Searching",
            self.choose_server,
            bg="#38BDF8",
            fg="#0F172A",
            hover_bg="#0EA5E9",
            font=("Segoe UI", 18, "bold"),
            padx=45,
            pady=16,
        )
        explore_btn.pack()

    def choose_server(self):
        """Let user choose between Ultimate vs Original server."""
        self.page_history = self.main_menu
        self.back_button.pack(side=tk.LEFT, padx=30, pady=20)
        self.clear_container()

        title_label = tk.Label(
            self.main_container,
            text="Select Server Environment",
            fg="#F8FAFC",
            bg="#0F172A",
            font=("Segoe UI", 24, "bold"),
        )
        title_label.pack(pady=(20, 40))

        card_container = tk.Frame(self.main_container, bg="#0F172A")
        card_container.pack(pady=20)

        for s in self.server_list:
            card_frame = tk.Frame(card_container, bg="#1E293B", padx=35, pady=35)
            card_frame.pack(side=tk.LEFT, padx=20)

            srv_title = tk.Label(
                card_frame,
                text=f"Atrasis {s.capitalize()}",
                fg="#38BDF8",
                bg="#1E293B",
                font=("Segoe UI", 22, "bold"),
            )
            srv_title.pack(pady=(0, 10))

            srv_desc = tk.Label(
                card_frame,
                text=f"Query dynamic data from the\n{s} server directly.",
                fg="#94A3B8",
                bg="#1E293B",
                font=("Segoe UI", 13),
                justify="center",
            )
            srv_desc.pack(pady=(0, 30))

            srv_btn = self.create_modern_button(
                card_frame,
                f"Select {s.capitalize()}",
                lambda srv=s: self.choose_type(srv),
                bg="#38BDF8",
                fg="#0F172A",
                hover_bg="#0EA5E9",
                font=("Segoe UI", 14, "bold"),
                padx=25,
                pady=12,
            )
            srv_btn.pack()

    def choose_type(self, server):
        """Let user select stats data type."""
        self.save_server_name = server
        self.page_history = self.choose_server
        self.back_button.pack(side=tk.LEFT, padx=30, pady=20)
        self.clear_container()

        title_label = tk.Label(
            self.main_container,
            text=f"Choose Category for Atrasis {server.capitalize()}",
            fg="#F8FAFC",
            bg="#0F172A",
            font=("Segoe UI", 24, "bold"),
        )
        title_label.pack(pady=(20, 40))

        card_container = tk.Frame(self.main_container, bg="#0F172A")
        card_container.pack(pady=20)

        for t in self.type_list:
            card_frame = tk.Frame(card_container, bg="#1E293B", padx=45, pady=40)
            card_frame.pack(side=tk.LEFT, padx=25)

            t_title = tk.Label(
                card_frame,
                text=t.capitalize(),
                fg="#34D399" if t == "users" else "#818CF8",
                bg="#1E293B",
                font=("Segoe UI", 24, "bold"),
            )
            t_title.pack(pady=(0, 10))

            t_desc = tk.Label(
                card_frame,
                text=f"View in-depth metrics & records\nfor {t.lower()}.",
                fg="#94A3B8",
                bg="#1E293B",
                font=("Segoe UI", 13),
                justify="center",
            )
            t_desc.pack(pady=(0, 35))

            t_btn = self.create_modern_button(
                card_frame,
                f"Search {t.capitalize()}",
                lambda typ=t: self.search_data(typ),
                bg="#34D399" if t == "users" else "#818CF8",
                fg="#0F172A",
                hover_bg="#10B981" if t == "users" else "#6366F1",
                font=("Segoe UI", 14, "bold"),
                padx=30,
                pady=12,
            )
            t_btn.pack()

    def search_data(self, data_type):
        """Accepts user string queries."""
        self.save_type_name = data_type
        self.page_history = lambda: self.choose_type(self.save_server_name)
        self.back_button.pack(side=tk.LEFT, padx=30, pady=20)
        self.clear_container()

        title_label = tk.Label(
            self.main_container,
            text=f"Find {data_type.capitalize()} Details",
            fg="#F8FAFC",
            bg="#0F172A",
            font=("Segoe UI", 24, "bold"),
        )
        title_label.pack(pady=(40, 25))

        form_frame = tk.Frame(self.main_container, bg="#1E293B", padx=45, pady=45)
        form_frame.pack(pady=15)

        input_label = tk.Label(
            form_frame,
            text=f"Enter {data_type[:-1].capitalize() if data_type != 'users' else 'Player'} Tag:",
            fg="#94A3B8",
            bg="#1E293B",
            font=("Segoe UI", 15, "bold"),
        )
        input_label.pack(anchor="w", pady=(0, 12))

        self.entry_tag = tk.Entry(
            form_frame,
            bg="#334155",
            fg="#F8FAFC",
            insertbackground="#F8FAFC",
            font=("Segoe UI", 18),
            relief=tk.FLAT,
            bd=0,
            justify="center",
        )
        self.entry_tag.pack(fill=tk.X, ipady=12, ipadx=10, pady=(0, 25))
        self.entry_tag.focus()

        search_btn = self.create_modern_button(
            form_frame,
            "Submit Query",
            self.check_entry,
            bg="#38BDF8",
            fg="#0F172A",
            hover_bg="#0EA5E9",
            font=("Segoe UI", 15, "bold"),
            pady=12,
        )
        search_btn.pack(fill=tk.X)

    def check_entry(self):
        """Validates entry fields and launches API stats search."""
        self.page_history = lambda: self.search_data(self.save_type_name)
        tag_provided = self.entry_tag.get().strip().lower()
        valid_tag = True
        if tag_provided.strip():
            if tag_provided.startswith("#"):
                tag_provided = tag_provided[1:]
            for character in tag_provided.strip():
                if character.upper() not in ["P", "Y", "L", "Q", "G", "R", "J", "C", "U", "V", "0", "2", "8", "9"]:
                    valid_tag = False

            if not valid_tag:
                self.show_error_message("Invalid Tag Format. Tag characters must only be from the standard CoC set.")
            else:
                try:
                    url = f"https://api.magic.atrasis.net/{self.save_server_name}/{self.save_type_name}/%23{tag_provided}"
                    r = requests.get(url, timeout=10)
                    if r.text.startswith('{"code"'):
                        self.show_error_message("No results found. Please check your spelling and try again.")
                    elif r.text.startswith('{"tag"'):
                        data = r.json()
                        if self.save_type_name == "users":
                            self.render_user_dashboard(data)
                        else:
                            self.render_clan_dashboard(data)
                except requests.exceptions.RequestException:
                    self.show_error_message("Connection timed out or network unreachable.")

    def render_user_dashboard(self, data):
        """Dashboard grid visualizing player statistical data."""
        self.clear_container()
        self.page_history = lambda: self.search_data("users")
        self.back_button.pack(side=tk.LEFT, padx=30, pady=20)

        header_frame = tk.Frame(self.main_container, bg="#0F172A")
        header_frame.pack(fill=tk.X, pady=(0, 25))

        name_label = tk.Label(
            header_frame,
            text=f"{data['name'].upper()} ({data['tag'].upper()})",
            fg="#F8FAFC",
            bg="#0F172A",
            font=("Segoe UI", 28, "bold"),
        )
        name_label.pack(side=tk.LEFT)

        clan_data = data.get('clan')
        if clan_data:
            role_text = clan_data["role"][0] + clan_data["role"][1:].lower()
            clan_text = f"Clan: {clan_data['name']} {clan_data['tag']} ({role_text})"

            clan_btn = self.create_modern_button(
                header_frame,
                "View Clan Details",
                lambda: self.view_clan_stats(clan_data['tag'][1:]),
                bg="#818CF8",
                fg="#0F172A",
                hover_bg="#6366F1",
                font=("Segoe UI", 11, "bold"),
                padx=15,
                pady=6,
            )
            clan_btn.pack(side=tk.RIGHT)

            clan_label = tk.Label(
                header_frame,
                text=clan_text,
                fg="#94A3B8",
                bg="#0F172A",
                font=("Segoe UI", 14, "bold"),
            )
            clan_label.pack(side=tk.RIGHT, padx=20)

        # Statistical layout grid
        grid_frame = tk.Frame(self.main_container, bg="#0F172A")
        grid_frame.pack(fill=tk.BOTH, expand=True)

        stats = [
            ("Town Hall", data.get('townHallLevel', "N/A"), "#38BDF8"),
            ("Exp Level", data.get('expLevel', "N/A"), "#34D399"),
            ("Builder Hall", data.get('builderHallLevel', "N/A"), "#F59E0B"),
            ("Trophies", data.get('trophies', "N/A"), "#FBBF24"),
            ("Best Trophies", data.get('bestTrophies', "N/A"), "#F43F5E"),
            ("Versus Trophies", data.get('versusTrophies', "N/A"), "#A78BFA"),
            ("Best Versus", data.get('bestVersusTrophies', "N/A"), "#EC4899"),
            ("Attack Wins", data.get('attackWins', "0"), "#10B981"),
            ("Defense Wins", data.get('defenseWins', "0"), "#F43F5E"),
            ("War Stars", data.get('warStars', "0"), "#F59E0B"),
        ]

        for i, (title, val, color) in enumerate(stats):
            row = i // 5
            col = i % 5

            card = tk.Frame(grid_frame, bg="#1E293B", padx=18, pady=18)
            card.grid(row=row, column=col, padx=10, pady=10, sticky="nsew")

            tk.Label(card, text=title.upper(), fg="#94A3B8", bg="#1E293B", font=("Segoe UI", 10, "bold")).pack(anchor="w")
            tk.Label(card, text=str(val), fg=color, bg="#1E293B", font=("Segoe UI", 24, "bold")).pack(anchor="w", pady=(5, 0))

        for c in range(5):
            grid_frame.columnconfigure(c, weight=1)
        for r in range(2):
            grid_frame.rowconfigure(r, weight=1)

    def render_clan_dashboard(self, data):
        """Dashboard grid visualizing clan statistical data."""
        self.clear_container()
        self.page_history = lambda: self.search_data("clans")
        self.back_button.pack(side=tk.LEFT, padx=30, pady=20)

        header_frame = tk.Frame(self.main_container, bg="#0F172A")
        header_frame.pack(fill=tk.X, pady=(0, 20))

        name_label = tk.Label(
            header_frame,
            text=f"{data['name'].upper()} ({data['tag'].upper()})",
            fg="#F8FAFC",
            bg="#0F172A",
            font=("Segoe UI", 28, "bold"),
        )
        name_label.pack(side=tk.LEFT)

        level_label = tk.Label(
            header_frame,
            text=f"Level {data['clanLevel']}",
            fg="#FBBF24",
            bg="#0F172A",
            font=("Segoe UI", 18, "bold"),
        )
        level_label.pack(side=tk.RIGHT)

        desc_label = tk.Label(
            self.main_container,
            text=data.get('description', 'No description provided.'),
            fg="#94A3B8",
            bg="#0F172A",
            font=("Segoe UI", 14),
            justify="left",
            wraplength=1200,
        )
        desc_label.pack(anchor="w", pady=(0, 30))

        grid_frame = tk.Frame(self.main_container, bg="#0F172A")
        grid_frame.pack(fill=tk.BOTH, expand=True)

        stats = [
            ("Clan Points", data.get('clanPoints', "N/A"), "#38BDF8"),
            ("Versus Points", data.get('clanVersusPoints', "N/A"), "#A78BFA"),
            ("Members", f"{data.get('members', 'N/A')} / 50", "#34D399"),
            ("War Frequency", data.get('warFrequency', "N/A"), "#F43F5E"),
            ("Required Trophies", data.get('requiredTrophies', "0"), "#FBBF24"),
            ("Required VS Trophies", data.get('requiredVersusTrophies', "0"), "#A78BFA"),
            ("War League", data.get('warLeague', {}).get('name', 'N/A'), "#38BDF8"),
            ("Required Town Hall", data.get('requiredTownhallLevel', "N/A"), "#EC4899"),
            ("Location", data.get('location', {}).get('name', 'N/A'), "#10B981"),
        ]

        for i, (title, val, color) in enumerate(stats):
            row = i // 3
            col = i % 3

            card = tk.Frame(grid_frame, bg="#1E293B", padx=22, pady=22)
            card.grid(row=row, column=col, padx=12, pady=12, sticky="nsew")

            tk.Label(card, text=title.upper(), fg="#94A3B8", bg="#1E293B", font=("Segoe UI", 11, "bold")).pack(anchor="w")
            tk.Label(card, text=str(val), fg=color, bg="#1E293B", font=("Segoe UI", 26, "bold")).pack(anchor="w", pady=(6, 0))

        for c in range(3):
            grid_frame.columnconfigure(c, weight=1)
        for r in range(3):
            grid_frame.rowconfigure(r, weight=1)

    def view_clan_stats(self, tag):
        """Displays direct clan stats from player info screen."""
        self.save_type_name = "clans"
        self.page_history = lambda: self.search_data("users")
        self.back_button.pack(side=tk.LEFT, padx=30, pady=20)

        try:
            url = f"https://api.magic.atrasis.net/{self.save_server_name}/clans/%23{tag}"
            r = requests.get(url, timeout=10)
            if r.text.startswith('{"code"'):
                self.show_error_message("No results found for this clan.")
            elif r.text.startswith('{"tag"'):
                data = r.json()
                self.render_clan_dashboard(data)
                self.page_history = lambda: self.search_data("users")
        except requests.exceptions.RequestException:
            self.show_error_message("Network error loading clan stats.")

    def show_error_message(self, message):
        """Renders an elegant customized alert card within application."""
        self.clear_container()

        err_card = tk.Frame(self.main_container, bg="#1E293B", padx=45, pady=45)
        err_card.pack(pady=65)

        err_title = tk.Label(
            err_card, text="⚠️ Notification", fg="#F43F5E", bg="#1E293B", font=("Segoe UI", 24, "bold")
        )
        err_title.pack(pady=(0, 15))

        err_desc = tk.Label(
            err_card, text=message, fg="#94A3B8", bg="#1E293B", font=("Segoe UI", 14), justify="center", wraplength=600
        )
        err_desc.pack(pady=(0, 35))

        ok_btn = self.create_modern_button(
            err_card,
            "Go Back",
            self.back,
            bg="#334155",
            hover_bg="#475569",
            font=("Segoe UI", 14, "bold"),
            padx=25,
            pady=12,
        )
        ok_btn.pack()

    def run(self):
        """Starts Python desktop event window."""
        self.window.mainloop()


if __name__ == "__main__":
    app = AtrasisModernApp()
    app.run()
