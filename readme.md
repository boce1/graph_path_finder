## 1. Prerequisites

Ensure Python 3 is installed and accessible from your terminal:

```bash
python3 --version
```

---

## 2. Initial Setup

### Create the Virtual Environment
Navigate to your project root directory and create an isolated `venv` folder:

```bash
python3 -m venv venv
```

### Activate the Environment
Before installing packages or running code, activate the environment so your terminal uses the isolated Python interpreter:

* **Linux / macOS:**
  ```bash
  source venv/bin/activate
  ```
* **Windows (Command Prompt):**
  ```cmd
  venv\Scripts\activate.bat
  ```
* **Windows (PowerShell):**
  ```powershell
  venv\Scripts\Activate.ps1
  ```

*(Verification: Your terminal prompt should now display `(venv)` at the beginning of the line.)*

### Install Dependencies
With `(venv)` active, install the project's required packages:

```bash
# Upgrade pip first (recommended)
pip install --upgrade pip

# Install from an existing requirements.txt
pip install -r requirements.txt
```

### Set up 
With `(venv)` active, install the project's required packages:

```bash
# Upgrade pip first (recommended)
pip install --upgrade pip

# Install from an existing requirements.txt
pip install -r requirements.txt

---

## 3. Expected Project Layout

Ensure your directory structure matches the following layout so relative paths like `"data/image.png"` resolve properly:

```text
project_root/
├── venv/
├── data/
│   └── image.png
├── main.py
└── requirements.txt
```

---

## 4. Configuring `main.py`

Your `main.py` serves as the entry point of the application. It defines a list of `PathRequest` objects and passes them into `GraphService` to load the graph data and render visualizations.

### `main.py` Example

```python
from your_package.models import PathRequest
from your_package.services import GraphService
from your_package.constants import DIJKSTRA_SOLVER, BELLMAN_FORMD_SOLVER  # Match your constant's exact spelling

if __name__ == "__main__":
    # 1. Define pathfinding requests
    path_requests = [
        PathRequest(
            file_path="data/image.png",
            solver_name=DIJKSTRA_SOLVER,
            start_node="1",
            end_node="6",
            separator=";",
            title="Dijkstra's Algorithm"
        ),
        PathRequest(
            file_path="data/image.png",
            solver_name=BELLMAN_FORMD_SOLVER,
            start_node="1",
            end_node="6",
            separator=";",
            title="Bellman-Ford Algorithm"
        )
    ]

    # 2. Initialize, load graph data, and render visualizations
    graph_service = GraphService(path_requests)
    graph_service.load()
    graph_service.visualize()
```

### `PathRequest` Parameter Breakdown

* **`file_path`**: Path to the input file (e.g., `"data/image.png"` or `"data/graph.csv"`) relative to the project root.
* **`solver_name`**: Constant specifying the shortest-path algorithm (`DIJKSTRA_SOLVER` or `BELLMAN_FORMD_SOLVER`).
* **`start_node` / `end_node`**: Source and target node identifiers as strings (`"1"`, `"6"`).
* **`separator`**: Delimiter used when parsing tabular/CSV structures (`";"`).
* **`title`**: Label displayed on the generated graph plot.

*(Note: Python does not require trailing semicolons `;` at the end of statements such as `graph_service.visualize()`, and double-check the spelling of `BELLMAN_FORMD_SOLVER` against your constants module.)*

---

