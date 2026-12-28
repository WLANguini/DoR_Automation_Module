DoR Automation Module (Distribution of Returns)

DoR_Automation_Module is an automated Python pipeline designed for the quantitative analysis of financial return distributions (Distribution of Returns). The application automatically fetches historical market data for one or more tickers across multiple timeframes, computes descriptive statistics, frequency tables, standard deviations, and correlation matrices, and outputs a comprehensive Excel report (Master_DoR.xlsx) with embedded histograms.

Key Features

Automated Multi-Timeframe Data Collection: Fetches the full available historical data (period="max") via the Yahoo Finance API across 4 timeframes: Daily (1d), Weekly (1wk), Monthly (1mo), and Quarterly (3mo).

Data Cleaning & Preprocessing: Drops unnecessary columns (Volume, Dividends, Stock Splits), sorts records in reverse chronological order, and computes percentage returns:

O-C Returns (Open-to-Close)

H-L Returns (High-to-Low)

C-C Returns (Close-to-Close)

Descriptive Statistics: Automatically calculates summary metrics for C-C and H-L series, including mean, standard deviation, min/max, kurtosis, skewness, standard error, sample variance, and range.

Frequency & Probability Tables: Groups returns into timeframe-specific bins, computing absolute frequency, Probability %, and Cumulative %.

Average Returns Analysis: Splits observations into positive, negative, and zero return categories, calculating mean return, count, frequency, and Frequency Adjusted Returns.

Standard Deviation Analysis (Empirical Rule): Compares the actual distribution of returns within $\pm 1\sigma$, $\pm 2\sigma$, and $\pm 3\sigma$ intervals against the theoretical normal distribution (68.27%, 95.45%, 99.73%).

Automated Visualization: Generates frequency bar-chart histograms (matplotlib) in memory and embeds them directly into the Excel worksheets.

Portfolio Summary & Correlation:

Creates an Overview sheet containing standard deviations (C-C and H-L) for every ticker and timeframe.

Creates a Correlation Table sheet based on weekly C-C returns and automatically computes the Avg Portfolio Correlation.

Project Structure

DoR_Automation_Module/
├── datasets/
│   └── Master_DoR.xlsx           # Auto-generated master Excel report
├── notebooks/
│   ├── AAPL_DoR_Daily.xlsx       # Sample dataset for testing
│   └── notebook_test.ipynb       # Jupyter Notebook for experiments
├── src/
│   ├── __init__.py
│   ├── AAPL_DoR_Daily.xlsx       # Reference file used by returns_table.py
│   ├── data_cleaning.py          # Column dropping, sorting, and "nan%" cleanup
│   ├── data_preprocessing.py     # Return calculations (O-C, H-L, C-C) and formatting
│   ├── desctiptive_statistics.py # Descriptive statistics for C-C and H-L returns
│   ├── freq_table.py             # Frequency tables and bin-based histograms
│   ├── graph_dor.py              # Matplotlib bar-chart generation and Excel image conversion
│   ├── main_pipeline.py          # Main orchestrator script for the pipeline
│   ├── returns_table.py          # Average returns breakdown and Excel writer helper
│   └── standard_dev_table.py     # ±1σ, ±2σ, ±3σ interval analysis and Excel writer helper
├── __init__.py
├── README.md
└── requirements.txt

Libraries & Technologies Used

pandas – tabular data manipulation, binning (cut), aggregations, and correlation matrices.

numpy – numerical operations, bin edge generation (arange, inf), and upper-triangular matrix masking for portfolio correlation.

yfinance – downloading historical market data from Yahoo Finance.

openpyxl – reading, writing, styling Excel files (.xlsx), and embedding images.

matplotlib – generating return distribution histograms.

Python Standard Library: os, io (for saving charts to in-memory BytesIO buffers without writing temporary files to disk).

Installation

Clone the repository:

git clone <repository-url>
cd DoR_Automation_Module

Create and activate a virtual environment (optional, recommended):

python -m venv venv
# Windows:
venv\Scripts\activate
# Linux/macOS:
source venv/bin/activate

Install dependencies:

pip install -r requirements.txt

Usage

Run the main pipeline script from the parent directory of DoR_Automation_Module so that package imports (DoR_Automation_Module.src...) and MASTER_PATH resolve properly:

python -m DoR_Automation_Module.src.main_pipeline

When prompted, enter one or more stock tickers separated by commas:

Insert Tick (separated by comma): AAPL, MSFT, NVDA

Generated Output

The final report is saved to DoR_Automation_Module/datasets/Master_DoR.xlsx and contains:

Individual Sheets ({TICKER}_{TIMEFRAME}_DoR) for each ticker and timeframe (Daily, Weekly, Monthly, Quarterly), including:

Cleaned historical data and calculated returns;

Frequency tables and descriptive statistics;

Average returns summary tables (starting at row 14);

Standard deviation tables (starting at row 19);

C-C and H-L histograms (anchored at cells I24 and P24).

Overview Sheet – comparative table of standard deviations across all analyzed tickers and timeframes.

Correlation Table Sheet – correlation matrix of weekly C-C returns along with the Avg Portfolio Correlation value.

Technical Notes

Temporary file ~$Master_DoR.xlsx: This is a lock file created by Microsoft Excel when Master_DoR.xlsx is open. Close Excel before re-running the pipeline to avoid permission errors when overwriting the file.

Global read in returns_table.py: The module currently loads DoR_Automation_Module/src/AAPL_DoR_Daily.xlsx at import time to compute df_avg_returns_CC and df_avg_returns_HL. Keep that file in src/ unless you wrap the test execution inside an if __name__ == "__main__": block.

Descriptive statistics filename: The module is named desctiptive_statistics.py and is imported using this exact spelling in main_pipeline.py.

License

This project is open source and available for personal and educational use. Feel free to add a specific license (e.g., MIT) as needed.