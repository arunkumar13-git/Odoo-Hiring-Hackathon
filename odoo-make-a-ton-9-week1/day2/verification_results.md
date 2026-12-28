# Day 2 – Environment Verification Results

**Verification Date:** `2026-12-28`  
**Operating System:** Windows 11

---

## Tool Verification Table

| Tool / Component | Command Run | Status | Actual Output / Version |
|---|---|---|---|
| Python | `python --version` | Verified | `Python 3.14.7` (`C:\Users\HP\AppData\Local\Python\pythoncore-3.14-64\python.exe`) |
| pip | `python -m pip --version` | Verified | `pip 26.3.1` |
| setuptools | `python -m pip show setuptools` | Verified | `84.2.1` |
| Git | `git --version` | Verified | `git version 2.55.0.windows.3` |
| VS Code | `code --version` | Verified | `1.143.1` |
| VS Code Python Extension | Checked in Extensions tab | `[Confirm in VS Code]` | `[Extension version]` |
| Jupyter (Optional) | `python -m jupyter --version` | Installed | `jupyter 1.1.1`, `notebook 7.7.0`, `ipykernel 7.4.0` |

---

## Automated Script Output (`day2/environment_check.py`)

```text
============================================================
DAY 2 - DEVELOPMENT ENVIRONMENT CHECK
============================================================
Operating System : Windows 11
Python Version   : 3.14.7
Python Executable: C:\Users\HP\AppData\Local\Python\pythoncore-3.14-64\python.exe
------------------------------------------------------------
pip         : [INSTALLED] pip 26.3.1 from C:\Users\HP\AppData\Local\Python\pythoncore-3.14-64\Lib\site-packages\pip (python 3.14)
Git         : [INSTALLED] git version 2.55.0.windows.3
VS Code     : [INSTALLED] 1.143.1
Jupyter     : [INSTALLED] Selected Jupyter core packages...
------------------------------------------------------------
Python Packages Check:
  pip         : [OK] 26.3.1
  setuptools  : [OK] 84.2.1
  jupyter     : [OK] 1.1.1
  notebook    : [OK] 7.7.0
  ipykernel   : [OK] 7.4.0
============================================================
```

## Jupyter Kernel Verification (`python -m jupyter kernelspec list`)

```text
Available kernels:
  blackrock-week1    C:\Users\HP\AppData\Roaming\jupyter\kernels\blackrock-week1
  python3            C:\Users\HP\AppData\Local\Python\pythoncore-3.14-64\share\jupyter\kernels\python3
```

## Notes / Issues Encountered
- Initial package check showed `setuptools` was missing.
- Resolved by installing `setuptools` (`84.2.1`) using `python -m pip install --upgrade setuptools`.
- Existing `blackrock-week1` and `python3` Jupyter kernels are already registered, so no duplicate kernel was created.

## Supporting Evidence
- Screenshot(s) saved in `evidence/day2/`
