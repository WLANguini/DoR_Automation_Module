# 📊 DoR Automation Module

![Python](https://img.shields.io/badge/Python-3.8%2B-blue?logo=python&logoColor=white) ![Pandas](https://img.shields.io/badge/Data-Pandas%20%7C%20NumPy-150458?logo=pandas&logoColor=white) ![Excel](https://img.shields.io/badge/Output-Excel%20\(.xlsx\)-217346?logo=microsoftexcel&logoColor=white) ![License](https://img.shields.io/badge/License-Open%20Source-lightgrey)

**Distribution of Returns (`DoR`)** is an automated Python pipeline that analyzes historical stock market data and generates a ready-to-use Excel report (`Master_DoR.xlsx`) packed with statistics, probability tables, correlation matrices, and charts.

---

## ✨ What It Does

* **Multi-Timeframe Analysis** — Fetches full market history (`Daily`, `Weekly`, `Monthly`, `Quarterly`) via Yahoo Finance.
* **Return Calculations** — Automatically computes `O-C` (*Open-to-Close*), `H-L` (*High-to-Low*), and `C-C` (*Close-to-Close*) percentage returns.
* **Deep Statistics** — Generates descriptive stats (`mean`, `std`, `skewness`, `kurtosis`, `range`), frequency distributions, and `±1σ / ±2σ / ±3σ` empirical rule checks.
* **Visual Reports** — Creates `C-C` and `H-L` histograms and embeds them directly into Excel sheets.
* **Portfolio Insights** — Compares volatility across tickers in an `Overview` sheet and builds a weekly `Correlation Table`.

---

## 🚀 Quick Start

### 1. Install Dependencies

```bash
git clone <repository-url>
cd DoR_Automation_Module
pip install -r requirements.txt
```

### 2. Run the Pipeline

Execute from the **parent directory** of `DoR_Automation_Module`:

```bash
python -m DoR_Automation_Module.src.main_pipeline
```

### 3. Enter Your Tickers

```text
Insert Tick (separated by comma): AAPL, MSFT, NVDA
```

Your report will be saved to **`datasets/Master_DoR.xlsx`**.

---

## 📂 Project Structure

```text
DoR_Automation_Module/
├── datasets/
│   └── Master_DoR.xlsx            # Final generated report
├── notebooks/
│   └── notebook_test.ipynb        # Scratchpad & experiments
├── src/
│   ├── main_pipeline.py           # Main entry point
│   ├── data_cleaning.py           # Data cleanup & sorting
│   ├── data_preprocessing.py      # Return formulas & formatting
│   ├── desctiptive_statistics.py  # Summary statistics (C-C & H-L)
│   ├── freq_table.py              # Binning & probability tables
│   ├── returns_table.py           # Avg returns breakdown & Excel writer
│   ├── standard_dev_table.py      # ±1σ, ±2σ, ±3σ distribution tables
│   └── graph_dor.py               # Matplotlib histogram generator
├── README.md
└── requirements.txt
```

---

## 📈 Output Overview

| Sheet | Contents |
| :--- | :--- |
| **`{TICKER}_{TIMEFRAME}_DoR`** | Cleaned data, returns, frequency tables, descriptive stats, average returns, std dev tables & embedded histograms. |
| **`Overview`** | Side-by-side standard deviation comparison across all tickers and timeframes. |
| **`Correlation Table`** | Weekly `C-C` return correlation matrix and average portfolio correlation. |

---

## 🛠️ Built With

`pandas` · `numpy` · `yfinance` · `openpyxl` · `matplotlib`

---

## 💡 Quick Notes

* Close `Master_DoR.xlsx` in Excel before re-running the script to avoid write-permission errors (`~$Master_DoR.xlsx` lock file).
* Keep `src/AAPL_DoR_Daily.xlsx` in place if importing `returns_table.py` directly.
* Open source for personal and educational use.