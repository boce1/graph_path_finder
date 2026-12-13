# Graph Path Finder

A Python shortest-path solver and visualizer implementing **Dijkstra** and **Bellman-Ford** algorithms, supporting CSV and OCR-based image table parsing with an interactive **Streamlit** web interface.

---

## 1. Prerequisites

Ensure Python 3 is installed and accessible from your terminal:

```bash
python3 --version
```

*(Note: If you are parsing table images via OCR, ensure **Tesseract OCR** is also installed on your system and available in your `PATH`.)*

---

## 2. Initial Setup

### Create the Virtual Environment
Navigate to your project root directory and create an isolated `venv` folder:

```bash
python3 -m venv venv
```

### Activate the Environment
Before installing packages or running the app, activate the environment so your terminal uses the isolated Python interpreter:

- **Linux / macOS:**
  ```bash
  source venv/bin/activate
  ```
- **Windows (Command Prompt):**
  ```cmd
  venv\Scripts\activate.bat
  ```
- **Windows (PowerShell):**
  ```powershell
  venv\Scripts\Activate.ps1
  ```

*(Verification: Your terminal prompt should now display `(venv)` at the beginning of the line.)*

### Install Dependencies
With `(venv)` active, upgrade `pip` and install the project's required packages (including `streamlit`):

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

---


## 3. Running the GUI

With `(venv)` activated in your project root directory, launch the Streamlit web interface:

```bash
python3 main.py
```

Once started, Streamlit will automatically open the application in your default browser (typically at `http://localhost:8501`).

### Using the Interface

Each row in the GUI corresponds to a `PathRequest` configuration:

- **File**: Upload or select the input graph file (e.g., `.png`/`.jpg` table image or `.csv` adjacency/edge table).
- **Separator**: Delimiter used when parsing CSV files (e.g., `;` or `,`).
- **Solver**: Select the shortest-path algorithm (`Dijkstra` or `Bellman-Ford`).
- **Start / End**: Enter the source and target node identifiers (e.g., `1` and `6`).
- **Title**: Custom title displayed on the rendered graph visualization.
- **Add / Remove Rows**: Add multiple rows to compare algorithms or run batch pathfinding requests side-by-side, or click the delete button (`🗑️`) on any row to remove it.


![screenshot](./data/gui_screen.png)