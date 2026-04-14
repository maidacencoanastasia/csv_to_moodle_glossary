# CSV → Moodle Glossary Converter

A simple desktop application that converts a two-column CSV file into a Moodle-compatible Glossary XML file, ready to import directly into any Moodle course.

---

## Features

- Clean Tkinter GUI — no command line required
- Auto-fills the output path when you select a CSV file
- Configurable glossary name
- Produces a standards-compliant Moodle XML glossary file
- Available as a standalone Windows EXE (no Python installation needed)

---

## CSV Format

The input CSV must have **two columns** with no header row:

```
"Question or concept","Answer or definition"
```

Example (`flashcards.csv`):

```csv
Care este definiția termenului „cercetare"?,"O studiere minuțioasă, efectuată sistematic..."
Ce reprezintă „metodologia"?,Totalitatea metodelor de cercetare folosite într-o anumită știință.
```

- Delimiter: comma `,`
- Encoding: UTF-8 (with or without BOM)
- Quoting: standard CSV quoting (fields containing commas or quotes must be wrapped in `"`)

---

## Output Format

The tool produces a Moodle Glossary XML file compatible with Moodle's **Import** feature (`Glossary → Import entries`).

Each CSV row becomes one glossary `<ENTRY>`:

```xml
<ENTRY>
  <CONCEPT>Question or concept</CONCEPT>
  <DEFINITION><p>Answer or definition</p></DEFINITION>
  ...
</ENTRY>
```

---

## Usage

### Option A — Run the EXE (Windows, no Python needed)

1. Download `CSV_to_Moodle.exe` from the `dist/` folder.
2. Double-click to launch.
3. Click **Browse…** next to *CSV File* and select your `.csv` file.
4. The *Output XML* path is filled in automatically (same folder, same name).  
   Change it if needed by clicking its **Browse…** button.
5. Optionally edit the **Glossary Name** (shown inside Moodle after import).
6. Click **Convert**.
7. A confirmation message shows how many entries were written.

### Option B — Run from source

**Requirements:** Python 3.9+ (tkinter is included in the standard library)

```bash
python main.py
```

---

## Building the EXE yourself

```bash
pip install pyinstaller
pyinstaller --onefile --windowed --name "CSV_to_Moodle" main.py
```

The executable is placed in the `dist/` folder.

---

## Importing into Moodle

1. Open your Moodle course and navigate to the **Glossary** activity.
2. Click **Import entries** (under the gear/administration menu).
3. Upload the generated `.xml` file.
4. Select the destination glossary and click **Submit**.

---

## Project Structure

```
csv_to_moodle_glossary/
├── main.py            # Application source code
├── flashcards.csv     # Example input file
├── moodle_format.xml  # Example output file
├── requirements.txt   # PyInstaller dependency
└── .gitignore
```

---

## License

MIT — free to use and modify.
