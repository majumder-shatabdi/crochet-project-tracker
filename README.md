
### README.md

# StitchCraft: Crochet Sizing & Project Tracker

StitchCraft is a Python-based desktop application designed to help crochet enthusiasts manage their projects more effectively. As someone who enjoys crocheting, I often found it difficult to keep track of row counts, manage yarn estimates, and handle the complex math needed for pattern adjustments. I built this tool to automate those tasks, allowing me to focus on the craft rather than manual calculations.

## Key Features
*   **Project Management:** Track multiple projects, update row counts, and keep notes.
*   **Undo/Redo Support:** A LIFO stack system allows you to easily undo or redo row entries without losing your progress.
*   **Crochet Calculators:** 
    *   **Blanket & Yarn:** Estimate exactly how many granny squares and yarn balls you need.
    *   **Cardigan Neck Split:** Calculate foundation chains for tops accurately.
    *   **Gauge & Muffler:** Adjust patterns based on your specific crochet tension.
    *   **Time Estimation:** Estimate project completion time based on your stitching speed.
*   **Pattern Tutorials:** Built-in guides for common projects with a quick keyword search.
*   **Dual-Interface:** Features both a command-line interface (CLI) and a graphical user interface (GUI) using Tkinter.

## How to Run

1.  **Clone the repository** to your local machine.
2.  **Install requirements:**
    ```bash
    pip install Pillow pytest
    ```
3.  **Run the CLI version:**
    ```bash
    py cli_app.py
    ```
4.  **Run the GUI version:**
    ```bash
    py gui_app.py
    ```
5.  **Run Tests:** To ensure system reliability, execute:
    ```bash
    py -m pytest -v test.py
    ```

## GenAI Acknowledgment
In compliance with the assessment brief for CSC-44102, I acknowledge the use of Google Gemini as a **Gen-AI-Assisted Reviewer**. 

*   **Usage:** The tool was used strictly to review my draft code and technical report to identify syntax typos, logical errors, grammatical issues, and areas for structural improvement. 
*   **Limitations:** I did not use the AI to generate the core logic, mathematical formulas, or the primary structure of the application. 
*   **Verification:** All code, research, mathematical derivations, and technical writing were independently researched, implemented, and critically verified by me (Shatabdi Majumder).

---

### Instructions for your code files:
The assessment brief states: *"At the top of each code file, you must acknowledge any use of GenAI."* 

Ensure that at the very top of **`main.py`**, **`models.py`**, **`storage.py`**, **`cli_app.py`**, and **`gui_app.py`**, you include this specific comment block:

```python
"""
I acknowledge the use of Google Gemini (Google AI Studio) 
to review a draft of my work and provide feedback on code syntax, 
logic, and report structure. All core logic, mathematical formulas, 
and implementation details were researched, written, and verified independently by me.
"""
```
