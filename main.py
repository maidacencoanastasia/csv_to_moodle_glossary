import tkinter as tk
from tkinter import filedialog, messagebox
import csv
import xml.etree.ElementTree as ET
from xml.dom import minidom
import os


def csv_to_moodle_xml(csv_path, xml_path, glossary_name):
    entries = []
    with open(csv_path, newline="", encoding="utf-8-sig") as f:
        reader = csv.reader(f)
        for row in reader:
            if len(row) >= 2 and row[0].strip():
                entries.append((row[0].strip(), row[1].strip()))

    root = ET.Element("GLOSSARY")
    info = ET.SubElement(root, "INFO")

    def add(parent, tag, text=""):
        el = ET.SubElement(parent, tag)
        el.text = text
        return el

    add(info, "NAME", glossary_name)
    add(info, "INTRO", "")
    add(info, "INTROFORMAT", "1")
    add(info, "ALLOWDUPLICATEDENTRIES", "0")
    add(info, "DISPLAYFORMAT", "dictionary")
    add(info, "SHOWSPECIAL", "1")
    add(info, "SHOWALPHABET", "1")
    add(info, "SHOWALL", "1")
    add(info, "ALLOWCOMMENTS", "0")
    add(info, "USEDYNALINK", "1")
    add(info, "DEFAULTAPPROVAL", "1")
    add(info, "GLOBALGLOSSARY", "0")
    add(info, "ENTBYPAGE", "10")

    entries_el = ET.SubElement(info, "ENTRIES")
    for concept, definition in entries:
        entry = ET.SubElement(entries_el, "ENTRY")
        add(entry, "CONCEPT", concept)
        add(entry, "DEFINITION", f"<p>{definition}</p>")
        add(entry, "FORMAT", "1")
        add(entry, "DEFINITIONTRUST", "0")
        add(entry, "USEDYNALINK", "1")
        add(entry, "CASESENSITIVE", "0")
        add(entry, "FULLMATCH", "0")
        add(entry, "TEACHERENTRY", "1")

    raw = ET.tostring(root, encoding="unicode")
    pretty = minidom.parseString(raw).toprettyxml(indent="  ")
    lines = pretty.split("\n")[1:]  # remove minidom's <?xml declaration
    xml_content = '<?xml version="1.0" encoding="UTF-8"?>\n' + "\n".join(lines)

    with open(xml_path, "w", encoding="utf-8") as f:
        f.write(xml_content)

    return len(entries)


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("CSV → Moodle Glossary Converter")
        self.resizable(False, False)
        self.configure(padx=24, pady=20)

        # CSV file row
        tk.Label(self, text="CSV File:").grid(row=0, column=0, sticky="w")
        self.csv_var = tk.StringVar()
        tk.Entry(self, textvariable=self.csv_var, width=50).grid(row=0, column=1, padx=(8, 4))
        tk.Button(self, text="Browse…", command=self.browse_csv).grid(row=0, column=2)

        # Output XML row
        tk.Label(self, text="Output XML:").grid(row=1, column=0, sticky="w", pady=(10, 0))
        self.xml_var = tk.StringVar()
        tk.Entry(self, textvariable=self.xml_var, width=50).grid(row=1, column=1, padx=(8, 4), pady=(10, 0))
        tk.Button(self, text="Browse…", command=self.browse_xml).grid(row=1, column=2, pady=(10, 0))

        # Glossary name row
        tk.Label(self, text="Glossary Name:").grid(row=2, column=0, sticky="w", pady=(10, 0))
        self.name_var = tk.StringVar(value="Imported Glossary")
        tk.Entry(self, textvariable=self.name_var, width=50).grid(
            row=2, column=1, padx=(8, 4), pady=(10, 0), sticky="w"
        )

        # Convert button
        tk.Button(
            self,
            text="Convert",
            command=self.convert,
            bg="#0078d4",
            fg="white",
            padx=14,
            pady=5,
        ).grid(row=3, column=0, columnspan=3, pady=(18, 0))

        # Status label
        self.status_var = tk.StringVar()
        self.status_label = tk.Label(self, textvariable=self.status_var, fg="green", wraplength=460)
        self.status_label.grid(row=4, column=0, columnspan=3, pady=(10, 0))

    def browse_csv(self):
        path = filedialog.askopenfilename(
            filetypes=[("CSV files", "*.csv"), ("All files", "*.*")]
        )
        if path:
            self.csv_var.set(path)
            if not self.xml_var.get():
                self.xml_var.set(os.path.splitext(path)[0] + ".xml")

    def browse_xml(self):
        path = filedialog.asksaveasfilename(
            defaultextension=".xml",
            filetypes=[("XML files", "*.xml"), ("All files", "*.*")],
        )
        if path:
            self.xml_var.set(path)

    def convert(self):
        csv_path = self.csv_var.get().strip()
        xml_path = self.xml_var.get().strip()
        glossary_name = self.name_var.get().strip() or "Imported Glossary"

        if not csv_path:
            messagebox.showerror("Error", "Please select a CSV file.")
            return
        if not os.path.isfile(csv_path):
            messagebox.showerror("Error", "CSV file not found.")
            return
        if not xml_path:
            messagebox.showerror("Error", "Please specify an output XML file.")
            return

        try:
            count = csv_to_moodle_xml(csv_path, xml_path, glossary_name)
            self.status_var.set(f"Done! {count} entries written to {os.path.basename(xml_path)}")
            self.status_label.config(fg="green")
        except Exception as e:
            messagebox.showerror("Conversion Error", str(e))
            self.status_var.set("")


if __name__ == "__main__":
    app = App()
    app.mainloop()
