# Employee Turnover Analytics

Predict and explain employee turnover, then translate insights into practical retention strategies.

## Project Structure
```
employee_turnover_analytics/
├── data/
├── notebooks/
│   └── Employee_Turnover_Analytics_Portfolio.ipynb
├── reports/
├── src/
│   ├── data_preprocessing.py
│   ├── modeling.py
│   └── visuals.py
├── app/
│   └── app.py
├── requirements.txt
└── README.md
```

**Data path in this workspace:** `/data/HR_comma_sep.csv`

## How to run
```bash
pip install -r requirements.txt
jupyter lab notebooks/Employee_Turnover_Analytics_Portfolio.ipynb
# or
streamlit run app/app.py
```

## Windows quick run guide (Streamlit)

If `streamlit` isn’t recognized even after installing `requirements.txt`, use one of the options below.

### Option A — Run via Python module (no PATH changes)
From the project folder:
```bat
py -m streamlit run app/app.py
```
(If you use `python` instead of `py`, run `python -m streamlit run app/app.py`.)

### Option B — Add Streamlit to your PATH
1. Verify where Streamlit is installed:
   ```bat
   py -m pip show streamlit
   py -m site --user-base
   ```
   You should see a base like `C:\Users\<you>\AppData\Roaming\Python\Python313`.  
   Add **this** Scripts path to your **User** PATH:
   ```
   C:\Users\<you>\AppData\Roaming\Python\Python313\Scripts
   ```
   Steps: *Environment Variables* → **User variables** → *Path* → *Edit* → *New* → paste the path → OK.  
   **Close and reopen** your terminal afterwards.

2. Test:
   ```bat
   where streamlit
   streamlit --version
   streamlit run app/app.py
   ```

### Option C — Create a small virtual environment (most robust)
Streamlit works very reliably with Python 3.12:
```bat
py -3.12 -m venv .venv
.\.venv\Scripts\activate
py -m pip install -U pip
py -m pip install -r requirements.txt
py -m streamlit run app/app.py
```

### Diagnostics (if it still fails)
```bat
py -V
where py
where python
py -m pip --version
py -m pip show streamlit
py -m streamlit --version
```

> Tip: Prefer `py -m pip install ...` and `py -m streamlit ...` so the same interpreter installs **and** runs Streamlit.

