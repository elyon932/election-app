<div align="center">

# Condominium Election System

</div>

<div align="center">

![Project Status](https://img.shields.io/badge/Status-Completed-brightgreen?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-blue?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.x-green?style=for-the-badge)
![Interface](https://img.shields.io/badge/Interface-Tkinter-orange?style=for-the-badge)

</div>

---

## Context
**Condominium Election System** is a desktop application for managing apartment-based voting. It focuses on object-oriented design and a clear separation between domain logic and user interface.

---

## Core Functionalities

* **Apartment Voting Rule:** Each unit can vote once, ensuring voting integrity.
* **Candidate Management:** Sequential candidate identifiers starting at 100, with support for multiple candidates per unit.
* **Resident Association:** Multiple residents can be linked to the same unit.
* **Vote Processing:** Enforces validation rules such as single vote per unit and valid candidate selection.
* **Result Visualization:** Generates a Matplotlib bar chart automatically when voting is complete or manually through the interface finalization option.
---

## Technical Specifications

| Component | Technology |
| :--- | :--- |
| **Language** | Python |
| **Interface** | Tkinter |
| **Visualization** | Matplotlib |
| **Environment** | uv (virtual environment management) |
| **Architecture** | Object-Oriented, modular (`main.py`, `interface.py`, `domain.py`) |

---

## Setup and Execution

### Environment Setup

```bash
git clone https://github.com/elyon932/election-app.git
cd election-app
uv sync
```

### Execution
```bash
python main.py
```

---

## Author

**Elyon Oliveira dos Santos**  
Software Developer

---

## License

This project is licensed under the MIT License.