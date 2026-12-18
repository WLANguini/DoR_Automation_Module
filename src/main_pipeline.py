import pandas as pd
import numpy as np
import yfinance as yf
import os
import openpyxl
from DoR_Automation_Module.src.data_cleaning import data_cleaning as clean_data, recleaning
from DoR_Automation_Module.src.data_preprocessing import processing_data, data_format
from DoR_Automation_Module.src.freq_table import CC_histogram_table, HL_histogram_table
from DoR_Automation_Module.src.desctiptive_statistics import add_descriptive_statistics_for_CC, add_descriptive_statistics_for_HL
from DoR_Automation_Module.src.returns_table import avg_returns_CC, avg_returns_HL, dataframe_writer
from DoR_Automation_Module.src.standard_dev_table import add_std_table_CC, add_std_table_HL, std_df_writer
from DoR_Automation_Module.src.graph_dor import add_std_graph
from DoR_Automation_Module.src.overview_table import create_overview_table

summary_rows = []

tick_imputer = input("Insert Tick (separated by comma): ")
ticks = [t.strip().upper() for t in tick_imputer.split(",") if t.strip()]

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
            
            FILE_PATH = f"DoR_Automation_Module/datasets/{i}_DoR_{name}.xlsx"
            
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
            

            
            df.to_excel(FILE_PATH, index=False)
            
            wb = openpyxl.load_workbook(FILE_PATH)
            ws = wb.active
            
            dataframe_writer(ws, cc_summary, start_row=13, start_col=9)
            dataframe_writer(ws, hl_summary, start_row=13, start_col=15)
            std_df_writer(ws, std_cc, start_row=18, start_col = 9)
            std_df_writer(ws, std_hl, start_row=18, start_col = 15)
            ws.add_image(histogram_cc, "I23")
            ws.add_image(histogram_hl, "P23")
            
            wb.save(FILE_PATH)
            
            print(f"Fisier {i}_DoR_{name} creat")
    
        summary_rows.append(row_data)
OVERVIEW_PATH = "DoR_Automation_Module/datasets/Overview_Table.xlsx"
create_overview_table(summary_rows, OVERVIEW_PATH)



