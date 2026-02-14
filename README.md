# Markdown Aufgabenverwaltung

> Ein Kommandozeilen-Aufgabenmanager, der Aufgaben im Markdown-Format mit regex-basierter Analyse und pytest-Testabdeckung speichert.

**Abschlussprojekt für Harvards CS50P** | [📹 Video-Demo](https://youtu.be/ElDv_rf2Aog)

---

## 🎯 Überblick

Ein Python-CLI-Tool, das Aufgaben in einer einzelnen `todo.md`-Datei unter Verwendung strukturierter Markdown-Syntax verwaltet. Entwickelt zum Üben von Datei-I/O, regulären Ausdrücken, objektorientiertem Design und umfassenden Tests.

**Hauptmerkmale:**
- Aufgaben mit Regex-Mustern parsen und validieren
- Aufgaben hinzufügen, auflisten, abschließen und nach Fälligkeitsdatum filtern
- Persistente Speicherung in menschenlesbarem Markdown
- 100% pytest-Testabdeckung

---

## 🛠️ Technologien

- **Python 3.x** - Kernsprache
- **Reguläre Ausdrücke** - Mustererkennung und Parsing
- **pytest** - Unit-Test-Framework
- **Datei-I/O** - Persistente Aufgabenspeicherung
- **OOP** - Saubere klassenbasierte Architektur

---

## 📋 Aufgabenformat

Jede Aufgabe folgt einem strikten Markdown-Format:

```markdown
- [ ] Write CS50P final project @school #python #cs50 !2025-08-15
- [x] Complete task example @work #coding !2025-08-01
```

**Syntax:**
- `- [ ]` / `- [x]` → Aufgabenstatus (unvollständig/vollständig)
- `@context` → Optionaler Kontext (einer pro Aufgabe)
- `#tag` → Optionale Tags (mehrere erlaubt, automatisch kleingeschrieben)
- `!YYYY-MM-DD` → Optionales Fälligkeitsdatum (ISO-Format)

---

## 🚀 Verwendung

### Installation

```bash
pip install -r requirements.txt
```

### Befehle

**Aufgabe hinzufügen:**
```bash
python project.py add "Write documentation" '@work' '#docs' '!2025-12-31'
```

**Alle Aufgaben auflisten:**
```bash
python project.py list
# Ausgabe:
# 0: - [ ] Write documentation @work #docs !2025-12-31
```

**Aufgabe als erledigt markieren:**
```bash
python project.py done 0
# Ausgabe:
# Marked as done: - [x] Write documentation @work #docs !2025-12-31
```

**Agenda anzeigen (Aufgaben, die heute oder früher fällig sind):**
```bash
python project.py agenda
python project.py agenda 2025-08-15  # Benutzerdefiniertes Datum
```

---

## 🧪 Testen

Vollständige Test-Suite ausführen:

```bash
pytest -q
```

**Testabdeckung umfasst:**
- Aufgaben-Parsing (gültige/ungültige Formate)
- Datei-I/O-Operationen
- Datumsfilterungslogik
- CLI-Befehlsverarbeitung
- Grenzfälle und Fehlerszenarien

---

## 🏗️ Architektur

**Klare Trennung der Zuständigkeiten:**

```python
class Task:
    @classmethod
    def from_line(cls, line: str) -> "Task"  # Parse Markdown → Task-Objekt
    
    def to_line(self) -> str                 # Task-Objekt → Markdown
    
    def is_due_on_or_before(self, target_date: date) -> bool
```

**Reine Funktionen für das Parsing:**
- `parse_task_line()` - Regex-basierte Textanalyse
- `format_task_dict()` - Dictionary → Markdown-Konvertierung
- `read_all_tasks()`, `write_tasks()` - Dateioperationen

**Regex-Muster:**
- `STATUS_PATTERN` - Entspricht `- [ ]` oder `- [x]`
- `DUE_PATTERN` - Extrahiert `!YYYY-MM-DD`
- `TAG_PATTERN` - Erfasst `#tag`
- `CONTEXT_PATTERN` - Erfasst `@context`

---

## 📂 Projektstruktur

```
project.py         # Hauptprogramm (338 Zeilen)
test_project.py    # Pytest-Test-Suite
todo.md            # Aufgabenspeicher (zur Laufzeit erstellt)
requirements.txt   # Abhängigkeiten (pytest)
README.md          # Dokumentation
```

---

## 💡 Design-Entscheidungen

1. **Markdown-Speicherung** → Menschenlesbar, versionskontrollfreundlich
2. **Regex-Parsing** → Robuste, wartbare Mustererkennung
3. **Klassenbasiertes Design** → Gekapselte Logik, einfaches Testen
4. **Reine Funktionen** → Testbare, vorhersagbare Transformationen
5. **Minimales CLI** → Einfaches Argument-Parsing, fokussierter Umfang

---

## 🔧 Bekannte Einschränkungen

- Shell-spezifische Anführungszeichen erforderlich für Sonderzeichen (`@`, `#`, `!`)
- Datumsangaben müssen im gültigen ISO-Format `YYYY-MM-DD` sein
- Ein Kontext und ein Fälligkeitsdatum pro Aufgabe
- Tags werden automatisch dedupliziert und kleingeschrieben

---

## 🚧 Zukünftige Erweiterungen

- [ ] Natürlichsprachige Datumsanalyse ("morgen", "nächster Montag")
- [ ] Sortierung nach Fälligkeitsdatum oder Tag
- [ ] Filtern nach Kontext/Tag in CLI
- [ ] Farbige Ausgabe für Status und Prioritäten
- [ ] Unterstützung wiederkehrender Aufgaben

---

## 📄 Lizenz

Bildungsprojekt - Erstellt als Abschlussaufgabe für CS50P

---

**Autor:** Javier Briceno  
**Kurs:** Harvard CS50's Introduction to Programming with Python  
**GitHub:** [@Javier-Briceno](https://github.com/Javier-Briceno)

---
---
---

# Markdown To-Do Manager

> A command-line task manager that stores tasks in Markdown format with regex-based parsing and pytest test coverage.

**Final Project for Harvard's CS50P** | [📹 Video Demo](https://youtu.be/ElDv_rf2Aog)

---

## 🎯 Overview

A Python CLI tool that manages tasks in a single `todo.md` file using structured Markdown syntax. Built to practice file I/O, regular expressions, object-oriented design, and comprehensive testing.

**Key Features:**
- Parse and validate tasks using regex patterns
- Add, list, complete, and filter tasks by due date
- Persistent storage in human-readable Markdown
- 100% pytest test coverage

---

## 🛠️ Technologies

- **Python 3.x** - Core language
- **Regular Expressions** - Pattern matching and parsing
- **pytest** - Unit testing framework
- **File I/O** - Persistent task storage
- **OOP** - Clean class-based architecture

---

## 📋 Task Format

Each task follows a strict Markdown format:

```markdown
- [ ] Write CS50P final project @school #python #cs50 !2025-08-15
- [x] Complete task example @work #coding !2025-08-01
```

**Syntax:**
- `- [ ]` / `- [x]` → Task status (incomplete/complete)
- `@context` → Optional context (one per task)
- `#tag` → Optional tags (multiple allowed, auto-lowercased)
- `!YYYY-MM-DD` → Optional due date (ISO format)

---

## 🚀 Usage

### Installation

```bash
pip install -r requirements.txt
```

### Commands

**Add a task:**
```bash
python project.py add "Write documentation" '@work' '#docs' '!2025-12-31'
```

**List all tasks:**
```bash
python project.py list
# Output:
# 0: - [ ] Write documentation @work #docs !2025-12-31
```

**Mark task as complete:**
```bash
python project.py done 0
# Output:
# Marked as done: - [x] Write documentation @work #docs !2025-12-31
```

**View agenda (tasks due today or earlier):**
```bash
python project.py agenda
python project.py agenda 2025-08-15  # Custom date
```

---

## 🧪 Testing

Run the full test suite:

```bash
pytest -q
```

**Test coverage includes:**
- Task parsing (valid/invalid formats)
- File I/O operations
- Date filtering logic
- CLI command handling
- Edge cases and error scenarios

---

## 🏗️ Architecture

**Clean separation of concerns:**

```python
class Task:
    @classmethod
    def from_line(cls, line: str) -> "Task"  # Parse Markdown → Task object
    
    def to_line(self) -> str                 # Task object → Markdown
    
    def is_due_on_or_before(self, target_date: date) -> bool
```

**Pure functions for parsing:**
- `parse_task_line()` - Regex-based text parsing
- `format_task_dict()` - Dictionary → Markdown conversion
- `read_all_tasks()`, `write_tasks()` - File operations

**Regex patterns:**
- `STATUS_PATTERN` - Matches `- [ ]` or `- [x]`
- `DUE_PATTERN` - Extracts `!YYYY-MM-DD`
- `TAG_PATTERN` - Captures `#tag`
- `CONTEXT_PATTERN` - Captures `@context`

---

## 📂 Project Structure

```
project.py         # Main program (338 lines)
test_project.py    # Pytest test suite
todo.md            # Task storage (created at runtime)
requirements.txt   # Dependencies (pytest)
README.md          # Documentation
```

---

## 💡 Design Decisions

1. **Markdown storage** → Human-readable, version-control friendly
2. **Regex parsing** → Robust, maintainable pattern matching
3. **Class-based design** → Encapsulated logic, easy testing
4. **Pure functions** → Testable, predictable transformations
5. **Minimal CLI** → Simple argument parsing, focused scope

---

## 🔧 Known Limitations

- Shell-specific quoting required for special characters (`@`, `#`, `!`)
- Dates must be valid ISO `YYYY-MM-DD` format
- One context and one due date per task
- Tags are automatically deduplicated and lowercased

---

## 🚧 Future Enhancements

- [ ] Natural language date parsing ("tomorrow", "next Monday")
- [ ] Sort by due date or tag
- [ ] Filter by context/tag in CLI
- [ ] Colorized output for status and priorities
- [ ] Recurring task support

---

## 📄 License

Educational project - Created as final assignment for CS50P

---

**Author:** Javier Briceno  
**Course:** Harvard CS50's Introduction to Programming with Python  
**GitHub:** [@Javier-Briceno](https://github.com/Javier-Briceno)
