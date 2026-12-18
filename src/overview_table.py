import pandas as pd
import numpy as np
import openpyxl

def create_overview_table(summary_rows: list[dict], FILEPATH):
    cols_order = [
        "Ticker",
        "CC_Daily", "CC_Weekly", "CC_Monthly", "CC_Quarterly",
        "HL_Daily", "HL_Weekly", "HL_Monthly", "HL_Quarterly"
    ]
    summary_df = pd.DataFrame(summary_rows)[cols_order]
    summary_df.to_excel(FILEPATH, index=False)
    
    print(f"Overview Table Created: {FILEPATH}")
    
    