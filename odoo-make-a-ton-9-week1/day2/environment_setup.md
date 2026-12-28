# Day 2 – Windows Development Environment Setup Guide

This guide explains how to install and verify **Python**, **Visual Studio Code**, the **Python extension**, **Git**, and **Jupyter Notebook (optional)** on Windows.

---

## 1. Python Installation and Verification

1. Download the latest Python 3.x installer for Windows from [https://www.python.org/downloads/](https://www.python.org/downloads/).
2. Run the installer.
3. **Important:** Check the box **"Add python.exe to PATH"** at the bottom of the installer before clicking **Install Now**.
4. Open PowerShell or Command Prompt and verify:

```bash
python --version
python -m pip --version
```

---

## 2. Visual Studio Code Installation

1. Download Visual Studio Code for Windows from [https://code.visualstudio.com/](https://code.visualstudio.com/).
2. Run the installer and keep **"Add to PATH"** checked.
3. Restart your terminal and verify:

```bash
code --version
```

---

## 3. Python Extension Installation in VS Code

1. Open Visual Studio Code.
2. Click the **Extensions** icon on the left sidebar (or press `Ctrl+Shift+X`).
3. Search for **Python** (published by **Microsoft**, ID: `ms-python.python`) and click **Install**.
4. Open any `.py` file and check the bottom-right status bar to confirm your Python interpreter is selected.

---

## 4. Git Installation and Verification

1. Download Git for Windows from [https://git-scm.com/download/win](https://git-scm.com/download/win).
2. Run the installer with the recommended default settings.
3. Open a new terminal and verify:

```bash
git --version
```

4. Configure your Git identity (only if not already configured):

```bash
git config --global user.name "Your Name"
git config --global user.email "your.email@example.com"
```

---

## 5. Jupyter Notebook (Optional)

Jupyter Notebook is optional for running interactive Python cells. Check if it is already installed:

```bash
python -m jupyter --version
```

If Jupyter is not installed, install it using:

```bash
python -m pip install jupyter notebook ipykernel
```

To launch Jupyter Notebook:

```bash
python -m jupyter notebook
```

---

## 6. Automated Verification Script

Run the included check script from the project root:

```bash
python day2/environment_check.py
```

---

## 7. Common Errors & Troubleshooting

| Issue | Likely Cause | Fix |
|---|---|---|
| `'python' is not recognized` | Python was not added to PATH during installation. | Re-run the Python installer -> Modify -> check **Add Python to environment variables**, or add Python's install folder to System PATH and restart the terminal. |
| `'git' is not recognized` | Git is not installed or terminal was not restarted. | Install Git for Windows and open a new terminal window. |
| `'code' is not recognized` | VS Code PATH option was not enabled. | Open VS Code -> press `Ctrl+Shift+P` -> run **Shell Command: Install 'code' command in PATH** (or add VS Code's `bin` folder to PATH). |
| `No module named pip` | `pip` was skipped or corrupted. | Run `python -m ensurepip --upgrade` to restore `pip`. |
| VS Code uses wrong Python | Multiple Python versions installed. | Press `Ctrl+Shift+P` in VS Code -> **Python: Select Interpreter** -> choose your primary Python 3.x interpreter. |
