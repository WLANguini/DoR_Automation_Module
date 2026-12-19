import pandas as pd
import numpy as np
import yfinance as yf
import os
import openpyxl
from openpyxl.styles import PatternFill
from DoR_Automation_Module.src.data_cleaning import data_cleaning as clean_data, recleaning
from DoR_Automation_Module.src.data_preprocessing import processing_data, data_format
from DoR_Automation_Module.src.freq_table import CC_histogram_table, HL_histogram_table
from DoR_Automation_Module.src.desctiptive_statistics import add_descriptive_statistics_for_CC, add_descriptive_statistics_for_HL
from DoR_Automation_Module.src.returns_table import avg_returns_CC, avg_returns_HL, dataframe_writer
from DoR_Automation_Module.src.standard_dev_table import add_std_table_CC, add_std_table_HL, std_df_writer
from DoR_Automation_Module.src.graph_dor import add_std_graph


MASTER_PATH = "DoR_Automation_Module/datasets/Master_DoR.xlsx"

summary_rows = []


tick_imputer = input("Insert Tick (separated by comma): ")
ticks = [t.strip().upper() for t in tick_imputer.split(",") if t.strip()]

with pd.ExcelWriter(MASTER_PATH, engine="openpyxl") as file_writer:
    extras = {
        
    }
    
    cc_weekly_returns = {
        
    }
    
    for i in ticks:
            ticker = yf.Ticker(i)
            row_data = {
                "Ticker" : i
                }
            
            
            
            timeframes = {
                "Daily" : "1d",
                "Weekly" : "1wk",
                "Monthly" : "1mo",
                "Quarterly" : "3mo"
            }

            for name, interval in timeframes.items():
                
                sheet_name = f"{i}_{name}_DoR"
                
                data = ticker.history(period = "max", interval = interval)
                df = pd.DataFrame(data)
                df = df.reset_index()
                df = clean_data(df)
                df = processing_data(df)
                freq_table_CC = CC_histogram_table(df, name)
                df = pd.concat(
                        [df.reset_index(drop=True), freq_table_CC.reset_index(drop=True)], axis=1
                    )
                df = add_descriptive_statistics_for_CC(df)
                freq_table_Hl = HL_histogram_table(df, name)
                df = pd.concat(
                        [df.reset_index(drop=True), freq_table_Hl.reset_index(drop=True)], axis=1
                    )
                df = add_descriptive_statistics_for_HL(df)
                cc_summary = avg_returns_CC(df)
                hl_summary = avg_returns_HL(df)
                df = data_format(df)
                df = recleaning(df)
                std_cc = add_std_table_CC(df).set_index("Standard deviation")
                std_hl = add_std_table_HL(df).set_index("Standard deviation")
                histogram_cc = add_std_graph(freq_table_CC, title="C-C Distribution of Returns")
                histogram_hl = add_std_graph(freq_table_Hl, title="H-L Distribution of Returns")
                row_data[f"CC_{name}"] = df["C-C Returns"].std()
                row_data[f"HL_{name}"] = df["H-L Returns"].std()
                

                
                df.to_excel(file_writer, sheet_name=sheet_name, index=False)
                
                extras[sheet_name] = (cc_summary, hl_summary, std_cc, std_hl, histogram_cc, histogram_hl)
                
                if name == "Weekly":
                    cc_weekly_returns[i] = df.set_index("Date")["C-C Returns"]
                
                print(f"{sheet_name} created")

            
                
            summary_rows.append(row_data)
            
    cols_order = [
        "Ticker",
        "CC_Daily", "CC_Weekly", "CC_Monthly", "CC_Quarterly",
        "HL_Daily", "HL_Weekly", "HL_Monthly", "HL_Quarterly"
    ]
    summary_df = pd.DataFrame(summary_rows)[cols_order]
    summary_df.to_excel(file_writer, sheet_name="Overview", index=False)
    
    correlation_table = pd.DataFrame(cc_weekly_returns).corr().round(3)
    correlation_table.to_excel(file_writer, sheet_name= "Correlation Table")
    return_df = pd.DataFrame(cc_weekly_returns).dropna()
    corr_matrix = return_df.corr()
    upper_triangle = corr_matrix.where(
    np.triu(np.ones(corr_matrix.shape), k=1).astype(bool)
    ).stack()
    avg_portfolio = round(upper_triangle.mean(), 3)

 
wb = openpyxl.load_workbook(MASTER_PATH)

for sheet_name, (cc_summary, hl_summary, std_cc, std_hl, histogram_cc, histogram_hl) in extras.items():
    ws = wb[sheet_name]
    dataframe_writer(ws, cc_summary, start_row=14, start_col=9)
    dataframe_writer(ws, hl_summary, start_row=14, start_col=15)
    std_df_writer(ws, std_cc, start_row=19, start_col = 9)
    std_df_writer(ws, std_hl, start_row=19, start_col = 15)
    ws.add_image(histogram_cc, "I24")
    ws.add_image(histogram_hl, "P24")

ws_corr = wb["Correlation Table"]
ws_corr.cell(row=1, column=len(correlation_table) + 3, value="Avg Portfolio Correlation")
ws_corr.cell(row=2, column=len(correlation_table) + 3, value=avg_portfolio)


wb.save(MASTER_PATH)
print(f"{MASTER_PATH} file created")
