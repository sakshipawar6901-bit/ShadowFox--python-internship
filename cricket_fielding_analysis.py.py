
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import csv
import os

# ==========================================
# CRICKET PERFORMANCE DASHBOARD
# ==========================================

FILE_NAME = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "cricket_players.csv"
)

BG = "#0F172A"
PANEL = "#1E293B"
INPUT = "#334155"
WHITE = "#F8FAFC"
GREEN = "#10B981"
BLUE = "#3B82F6"
RED = "#EF4444"
YELLOW = "#F59E0B"

FIELDS = [
    "Player", "Team", "Matches",
    "Runs", "Wickets", "Average"
]


class CricketDashboard:

    def __init__(self, root):

        self.root = root
        self.root.title("Cricket Pro - Performance Dashboard")
        self.root.geometry("1250x780")
        self.root.minsize(1000, 650)
        self.root.configure(bg=BG)

        self.entries = {}
        self.selected_player = None

        self.create_csv()
        self.setup_style()
        self.create_header()
        self.create_statistics()
        self.create_form()
        self.create_table()
        self.refresh_all()

    # ======================================
    # CSV
    # ======================================

    def create_csv(self):

        if not os.path.exists(FILE_NAME):

            with open(
                FILE_NAME, "w",
                newline="", encoding="utf-8-sig"
            ) as file:

                writer = csv.DictWriter(
                    file, fieldnames=FIELDS
                )
                writer.writeheader()

    def read_data(self):

        try:
            with open(
                FILE_NAME, "r",
                newline="", encoding="utf-8-sig"
            ) as file:

                return list(csv.DictReader(file))

        except Exception as error:

            messagebox.showerror(
                "File Error", str(error)
            )
            return []

    def save_data(self, data):

        with open(
            FILE_NAME, "w",
            newline="", encoding="utf-8-sig"
        ) as file:

            writer = csv.DictWriter(
                file, fieldnames=FIELDS
            )

            writer.writeheader()
            writer.writerows(data)

    # ======================================
    # STYLE
    # ======================================

    def setup_style(self):

        style = ttk.Style()
        style.theme_use("clam")

        style.configure(
            "Treeview",
            background=PANEL,
            foreground=WHITE,
            fieldbackground=PANEL,
            rowheight=35,
            font=("Segoe UI", 10)
        )

        style.configure(
            "Treeview.Heading",
            background="#334155",
            foreground=WHITE,
            font=("Segoe UI", 10, "bold"),
            padding=10
        )

        style.map(
            "Treeview",
            background=[("selected", "#2563EB")],
            foreground=[("selected", WHITE)]
        )

    # ======================================
    # HEADER
    # ======================================

    def create_header(self):

        header = tk.Frame(
            self.root,
            bg="#0B1220",
            height=95
        )

        header.pack(fill="x")
        header.pack_propagate(False)

        tk.Label(
            header,
            text="CRICKET PRO",
            bg="#0B1220",
            fg=WHITE,
            font=("Segoe UI", 25, "bold")
        ).pack(side="left", padx=30, pady=20)

        tk.Label(
            header,
            text="PLAYER PERFORMANCE ANALYTICS",
            bg="#0B1220",
            fg=GREEN,
            font=("Segoe UI", 11, "bold")
        ).pack(side="right", padx=30)

    # ======================================
    # STATISTICS
    # ======================================

    def create_statistics(self):

        container = tk.Frame(self.root, bg=BG)
        container.pack(fill="x", padx=20, pady=15)

        self.stat_labels = {}

        stats = [
            ("TOTAL PLAYERS", "players", BLUE),
            ("TOTAL MATCHES", "matches", GREEN),
            ("TOTAL RUNS", "runs", YELLOW),
            ("TOTAL WICKETS", "wickets", RED)
        ]

        for title, key, color in stats:

            card = tk.Frame(
                container,
                bg=PANEL,
                padx=20,
                pady=12
            )

            card.pack(
                side="left",
                fill="x",
                expand=True,
                padx=6
            )

            tk.Label(
                card,
                text=title,
                bg=PANEL,
                fg="#94A3B8",
                font=("Segoe UI", 9, "bold")
            ).pack(anchor="w")

            label = tk.Label(
                card,
                text="0",
                bg=PANEL,
                fg=color,
                font=("Segoe UI", 23, "bold")
            )

            label.pack(anchor="w", pady=5)

            self.stat_labels[key] = label

    # ======================================
    # BUTTON
    # ======================================

    def make_button(
        self, parent, text, color, command
    ):

        return tk.Button(
            parent,
            text=text,
            command=command,
            bg=color,
            fg=WHITE,
            activebackground=color,
            activeforeground=WHITE,
            font=("Segoe UI", 10, "bold"),
            relief="flat",
            cursor="hand2",
            padx=15,
            pady=11
        )

    # ======================================
    # FORM
    # ======================================

    def create_form(self):

        form = tk.Frame(
            self.root,
            bg=PANEL,
            padx=18,
            pady=14
        )

        form.pack(fill="x", padx=20, pady=5)

        tk.Label(
            form,
            text="PLAYER MANAGEMENT",
            bg=PANEL,
            fg=GREEN,
            font=("Segoe UI", 14, "bold")
        ).pack(anchor="w", pady=(0, 10))

        fields = [
            ("Player Name", "Player"),
            ("Team Name", "Team"),
            ("Matches Played", "Matches"),
            ("Total Runs", "Runs"),
            ("Total Wickets", "Wickets"),
            ("Batting Average", "Average")
        ]

        grid = tk.Frame(form, bg=PANEL)
        grid.pack(fill="x")

        for index, (label, key) in enumerate(fields):

            row = index // 3
            col = index % 3

            field = tk.Frame(grid, bg=PANEL)
            field.grid(
                row=row,
                column=col,
                padx=10,
                pady=6,
                sticky="ew"
            )

            tk.Label(
                field,
                text=label,
                bg=PANEL,
                fg="#CBD5E1",
                font=("Segoe UI", 9, "bold")
            ).pack(anchor="w", pady=4)

            entry = tk.Entry(
                field,
                bg=INPUT,
                fg=WHITE,
                insertbackground=WHITE,
                relief="flat",
                font=("Segoe UI", 11)
            )

            entry.pack(fill="x", ipady=8)

            self.entries[key] = entry

        for col in range(3):
            grid.columnconfigure(col, weight=1)

        # BUTTONS IN FIXED VISIBLE AREA

        buttons = tk.Frame(form, bg=PANEL)
        buttons.pack(fill="x", pady=(12, 0))

        self.make_button(
            buttons, "ADD PLAYER +",
            GREEN, self.add_player
        ).pack(side="left", padx=5)

        self.make_button(
            buttons, "UPDATE PLAYER",
            BLUE, self.update_player
        ).pack(side="left", padx=5)

        self.make_button(
            buttons, "DELETE PLAYER",
            RED, self.delete_player
        ).pack(side="left", padx=5)

        self.make_button(
            buttons, "CLEAR FORM",
            "#64748B", self.clear_form
        ).pack(side="left", padx=5)

    # ======================================
    # TABLE
    # ======================================

    def create_table(self):

        area = tk.Frame(
            self.root,
            bg=PANEL,
            padx=15,
            pady=12
        )

        area.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=12
        )

        top = tk.Frame(area, bg=PANEL)
        top.pack(fill="x", pady=(0, 12))

        tk.Label(
            top,
            text="PLAYER RECORDS",
            bg=PANEL,
            fg=WHITE,
            font=("Segoe UI", 14, "bold")
        ).pack(side="left")

        self.search = tk.Entry(
            top,
            bg=INPUT,
            fg=WHITE,
            insertbackground=WHITE,
            relief="flat",
            font=("Segoe UI", 10),
            width=25
        )

        self.search.pack(side="right", ipady=7)
        self.search.bind(
            "<KeyRelease>",
            self.search_records
        )

        tk.Label(
            top,
            text="SEARCH: ",
            bg=PANEL,
            fg=WHITE,
            font=("Segoe UI", 9, "bold")
        ).pack(side="right", padx=8)

        table_frame = tk.Frame(area, bg=PANEL)
        table_frame.pack(fill="both", expand=True)

        columns = (
            "Player", "Team", "Matches",
            "Runs", "Wickets", "Average"
        )

        self.tree = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings",
            selectmode="browse"
        )

        widths = [180, 150, 110, 110, 110, 120]

        for col, width in zip(columns, widths):

            self.tree.heading(col, text=col)

            self.tree.column(
                col,
                width=width,
                minwidth=80,
                anchor="center"
            )

        vertical = ttk.Scrollbar(
            table_frame,
            orient="vertical",
            command=self.tree.yview
        )

        horizontal = ttk.Scrollbar(
            table_frame,
            orient="horizontal",
            command=self.tree.xview
        )

        self.tree.configure(
            yscrollcommand=vertical.set,
            xscrollcommand=horizontal.set
        )

        self.tree.grid(
            row=0, column=0, sticky="nsew"
        )

        vertical.grid(
            row=0, column=1, sticky="ns"
        )

        horizontal.grid(
            row=1, column=0, sticky="ew"
        )

        table_frame.rowconfigure(0, weight=1)
        table_frame.columnconfigure(0, weight=1)

        self.tree.bind(
            "<<TreeviewSelect>>",
            self.select_player
        )

    # ======================================
    # VALIDATION
    # ======================================

    def get_form_data(self):

        data = {
            key: entry.get().strip()
            for key, entry in self.entries.items()
        }

        if not data["Player"] or not data["Team"]:

            messagebox.showwarning(
                "Required",
                "Please enter Player Name and Team Name."
            )

            return None

        try:

            for key in ["Matches", "Runs", "Wickets"]:

                value = int(data[key])

                if value < 0:
                    raise ValueError

            average = float(data["Average"])

            if average < 0:
                raise ValueError

            if int(data["Matches"]) == 0:
                raise ValueError

        except ValueError:

            messagebox.showerror(
                "Invalid Input",
                "Enter valid non-negative numbers. Matches must be greater than zero."
            )

            return None

        return data

    # ======================================
    # ADD PLAYER
    # ======================================

    def add_player(self):

        data = self.get_form_data()

        if data is None:
            return

        records = self.read_data()

        duplicate = any(
            r["Player"].lower() == data["Player"].lower()
            and r["Team"].lower() == data["Team"].lower()
            for r in records
        )

        if duplicate:

            messagebox.showwarning(
                "Duplicate",
                "This player already exists in this team."
            )

            return

        records.append(data)

        self.save_data(records)

        self.clear_form()
        self.refresh_all()

        messagebox.showinfo(
            "Success",
            "Player added successfully!"
        )

    # ======================================
    # REFRESH TABLE
    # ======================================

    def refresh_table(self, records=None):

        self.tree.delete(
            *self.tree.get_children()
        )

        if records is None:
            records = self.read_data()

        for index, record in enumerate(records):

            self.tree.insert(
                "",
                "end",
                iid=str(index),
                values=[
                    record.get(field, "")
                    for field in FIELDS
                ]
            )

    # ======================================
    # STATISTICS REFRESH
    # ======================================

    def refresh_all(self):

        records = self.read_data()

        self.refresh_table(records)

        self.stat_labels["players"].config(
            text=str(len(records))
        )

        self.stat_labels["matches"].config(
            text=str(sum(
                int(r["Matches"]) for r in records
            ))
        )

        self.stat_labels["runs"].config(
            text=str(sum(
                int(r["Runs"]) for r in records
            ))
        )

        self.stat_labels["wickets"].config(
            text=str(sum(
                int(r["Wickets"]) for r in records
            ))
        )

    # ======================================
    # SEARCH
    # ======================================

    def search_records(self, event=None):

        keyword = self.search.get().strip().lower()

        records = self.read_data()

        filtered = [
            r for r in records
            if keyword in r["Player"].lower()
            or keyword in r["Team"].lower()
        ]

        self.refresh_table(filtered)

    # ======================================
    # SELECT PLAYER
    # ======================================

    def select_player(self, event=None):

        selected = self.tree.selection()

        if not selected:
            return

        index = int(selected[0])

        records = self.read_data()

        if index >= len(records):
            return

        record = records[index]

        self.selected_player = (
            record["Player"], record["Team"]
        )

        for key in FIELDS:

            self.entries[key].delete(0, tk.END)

            self.entries[key].insert(
                0, record[key]
            )

    # ======================================
    # UPDATE
    # ======================================

    def update_player(self):

        if not self.selected_player:

            messagebox.showwarning(
                "Select Player",
                "Select a player from the table first."
            )

            return

        data = self.get_form_data()

        if data is None:
            return

        records = self.read_data()

        old_name, old_team = self.selected_player

        if any(
            r["Player"].lower() == data["Player"].lower()
            and r["Team"].lower() == data["Team"].lower()
            and (r["Player"], r["Team"]) != (old_name, old_team)
            for r in records
        ):

            messagebox.showwarning(
                "Duplicate",
                "This player already exists in this team."
            )

            return

        for record in records:

            if (
                record["Player"],
                record["Team"]
            ) == self.selected_player:

                record.update(data)
                break

        self.save_data(records)

        self.clear_form()
        self.refresh_all()

        messagebox.showinfo(
            "Updated",
            "Player updated successfully!"
        )

    # ======================================
    # DELETE
    # ======================================

    def delete_player(self):

        if not self.selected_player:

            messagebox.showwarning(
                "Select Player",
                "Select a player first."
            )

            return

        confirm = messagebox.askyesno(
            "Confirm",
            "Are you sure you want to delete this player?"
        )

        if not confirm:
            return

        records = self.read_data()

        records = [
            r for r in records
            if (
                r["Player"],
                r["Team"]
            ) != self.selected_player
        ]

        self.save_data(records)

        self.clear_form()
        self.refresh_all()

        messagebox.showinfo(
            "Deleted",
            "Player deleted successfully!"
        )

    # ======================================
    # CLEAR FORM
    # ======================================

    def clear_form(self):

        for entry in self.entries.values():
            entry.delete(0, tk.END)

        self.selected_player = None

        self.tree.selection_remove(
            self.tree.selection()
        )

        self.search.delete(0, tk.END)

        self.refresh_table()

    # ======================================
    # START APPLICATION
    # ======================================


if __name__ == "__main__":

    root = tk.Tk()

    app = CricketDashboard(root)

    root.mainloop()
