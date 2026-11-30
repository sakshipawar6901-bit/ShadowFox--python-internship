import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import requests
from bs4 import BeautifulSoup
import csv
import threading

# MAIN WINDOW
root = tk.Tk()
root.title("Web Scraper Pro - Dashboard")
root.geometry("1000x650")
root.minsize(850, 550)
root.configure(bg="#101426")

BG = "#101426"
PANEL = "#1B2340"
PURPLE = "#805AD5"
WHITE = "#FFFFFF"
MUTED = "#AAB4CC"
GREEN = "#22C55E"

data = []

# HEADER
header = tk.Frame(root, bg=BG)
header.pack(fill="x", padx=25, pady=(15, 8))

tk.Label(
    header,
    text="WEB SCRAPER PRO",
    font=("Segoe UI", 23, "bold"),
    bg=BG,
    fg=WHITE
).pack(anchor="w")

tk.Label(
    header,
    text="Professional Website Data Extraction Tool",
    font=("Segoe UI", 10),
    bg=BG,
    fg=MUTED
).pack(anchor="w")

# URL SECTION
url_frame = tk.Frame(root, bg=PANEL, padx=18, pady=12)
url_frame.pack(fill="x", padx=25, pady=8)

tk.Label(
    url_frame,
    text="ENTER WEBSITE URL",
    font=("Segoe UI", 10, "bold"),
    bg=PANEL,
    fg=WHITE
).pack(anchor="w")

url_entry = tk.Entry(
    url_frame,
    font=("Segoe UI", 12),
    bg="#283454",
    fg=WHITE,
    insertbackground=WHITE,
    relief="flat"
)
url_entry.pack(fill="x", pady=10, ipady=8)

url_entry.insert(0, "https://quotes.toscrape.com/")

# BUTTON FUNCTIONS

def show_results(extracted):
    global data
    data = extracted

    for item in tree.get_children():
        tree.delete(item)

    for row in data:
        tree.insert("", "end", values=row)

    total_label.config(text=str(len(data)))
    status_label.config(text="Success", fg=GREEN)
    scrape_button.config(state="normal")


def show_error(error):
    status_label.config(text="Failed", fg="#F87171")
    scrape_button.config(state="normal")
    messagebox.showerror("Scraping Error", error)


def scrape_website():

    url = url_entry.get().strip()

    if not url.startswith(("http://", "https://")):
        messagebox.showerror("Invalid URL", "Enter a valid website URL.")
        return

    scrape_button.config(state="disabled")
    status_label.config(text="Loading...", fg="#FACC15")

    def worker():
        try:
            response = requests.get(
                url,
                headers={"User-Agent": "Mozilla/5.0"},
                timeout=15
            )

            response.raise_for_status()

            soup = BeautifulSoup(response.text, "html.parser")

            quotes = soup.find_all("div", class_="quote")

            extracted = []

            for quote in quotes:

                text = quote.find("span", class_="text")
                author = quote.find("small", class_="author")
                tags = quote.find_all("a", class_="tag")

                if text and author:

                    tag_list = [
                        tag.get_text(strip=True)
                        for tag in tags
                    ]

                    extracted.append([
                        text.get_text(strip=True),
                        author.get_text(strip=True),
                        ", ".join(tag_list)
                    ])

            if not extracted:
                raise ValueError(
                    "No quotes found. Please use Quotes to Scrape website."
                )

            root.after(0, lambda: show_results(extracted))

        except Exception as error:
            root.after(0, lambda err=str(error): show_error(err))

    threading.Thread(target=worker, daemon=True).start()


def export_csv():

    if not data:
        messagebox.showwarning(
            "No Data",
            "First scrape the website."
        )
        return

    file_path = filedialog.asksaveasfilename(
        defaultextension=".csv",
        initialfile="scraped_data.csv",
        filetypes=[("CSV Files", "*.csv")]
    )

    if not file_path:
        return

    try:
        with open(
            file_path,
            "w",
            newline="",
            encoding="utf-8-sig"
        ) as file:

            writer = csv.writer(file)
            writer.writerow(["Quote", "Author", "Tags"])
            writer.writerows(data)

        messagebox.showinfo(
            "Success",
            "CSV file saved successfully!"
        )

    except Exception as error:
        messagebox.showerror("Export Error", str(error))


# BUTTONS - NOW ABOVE THE TABLE
button_frame = tk.Frame(root, bg=BG)
button_frame.pack(fill="x", padx=25, pady=8)

scrape_button = tk.Button(
    button_frame,
    text="  SCRAPE DATA  ",
    command=scrape_website,
    bg=PURPLE,
    fg=WHITE,
    font=("Segoe UI", 11, "bold"),
    relief="flat",
    cursor="hand2",
    padx=15,
    pady=10
)
scrape_button.pack(side="left")

export_button = tk.Button(
    button_frame,
    text="  EXPORT CSV  ",
    command=export_csv,
    bg="#263653",
    fg=WHITE,
    font=("Segoe UI", 11, "bold"),
    relief="flat",
    cursor="hand2",
    padx=15,
    pady=10
)
export_button.pack(side="left", padx=12)

# STATISTICS
stats_frame = tk.Frame(root, bg=BG)
stats_frame.pack(fill="x", padx=25, pady=8)

card1 = tk.Frame(stats_frame, bg=PANEL, padx=15, pady=8)
card1.pack(side="left", fill="x", expand=True, padx=5)

tk.Label(
    card1,
    text="TOTAL RECORDS",
    bg=PANEL,
    fg=MUTED,
    font=("Segoe UI", 10)
).pack(anchor="w")

total_label = tk.Label(
    card1,
    text="0",
    bg=PANEL,
    fg=WHITE,
    font=("Segoe UI", 20, "bold")
)
total_label.pack(anchor="w")

card2 = tk.Frame(stats_frame, bg=PANEL, padx=15, pady=8)
card2.pack(side="left", fill="x", expand=True, padx=5)

tk.Label(
    card2,
    text="SCRAPING STATUS",
    bg=PANEL,
    fg=MUTED,
    font=("Segoe UI", 10)
).pack(anchor="w")

status_label = tk.Label(
    card2,
    text="Ready",
    bg=PANEL,
    fg=WHITE,
    font=("Segoe UI", 20, "bold")
)
status_label.pack(anchor="w")

# DATA TABLE
table_frame = tk.Frame(root, bg=PANEL, padx=12, pady=10)
table_frame.pack(fill="both", expand=True, padx=25, pady=8)

tk.Label(
    table_frame,
    text="EXTRACTED WEBSITE DATA",
    font=("Segoe UI", 12, "bold"),
    bg=PANEL,
    fg=WHITE
).pack(anchor="w", pady=(0, 8))

style = ttk.Style()
style.theme_use("clam")

style.configure(
    "Treeview",
    background="#202943",
    foreground=WHITE,
    fieldbackground="#202943",
    rowheight=30,
    font=("Segoe UI", 9)
)

style.configure(
    "Treeview.Heading",
    background=PURPLE,
    foreground=WHITE,
    font=("Segoe UI", 10, "bold")
)

style.map(
    "Treeview",
    background=[("selected", "#55418C")]
)

columns = ("Quote", "Author", "Tags")

tree = ttk.Treeview(
    table_frame,
    columns=columns,
    show="headings"
)

tree.heading("Quote", text="QUOTE")
tree.heading("Author", text="AUTHOR")
tree.heading("Tags", text="TAGS")

tree.column("Quote", width=500)
tree.column("Author", width=160)
tree.column("Tags", width=200)

scrollbar = ttk.Scrollbar(
    table_frame,
    orient="vertical",
    command=tree.yview
)

tree.configure(yscrollcommand=scrollbar.set)

tree.pack(side="left", fill="both", expand=True)
scrollbar.pack(side="right", fill="y")

# FOOTER
tk.Label(
    root,
    text="WEB SCRAPER PRO | Developed using Python",
    bg=BG,
    fg=MUTED,
    font=("Segoe UI", 9)
).pack(pady=8)

# RUN APPLICATION
root.mainloop()
