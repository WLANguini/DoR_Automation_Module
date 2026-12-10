import pandas as pd
import numpy as np
import openpyxl
from DoR_Automation_Module.src.freq_table import CC_histogram_table, HL_histogram_table

df = pd.read_excel("DoR_Automation_Module/datasets/AAPL_DoR_Daily.xlsx")
cc_freq_table = CC_histogram_table(df, "Daily")
hl_freq_table = HL_histogram_table(df, "Daily")



print(cc_freq_table)
print(hl_freq_table)
