import pandas as pd
import numpy as np
import openpyxl
import io
import matplotlib.pyplot as plt
from openpyxl.drawing.image import Image
from DoR_Automation_Module.src.freq_table import CC_histogram_table, HL_histogram_table

df = pd.read_excel("DoR_Automation_Module/datasets/AAPL_DoR_Daily.xlsx")
cc_freq_table = CC_histogram_table(df, "Daily")
hl_freq_table = HL_histogram_table(df, "Daily")

def add_std_graph(freq_table):
    fig = plt.figure(figsize = (10, 5))
    bars = plt.bar(freq_table["Range"], freq_table["Frequency"])
    for bar in bars:
        yval = bar.get_height()
        plt.text(bar.get_x() + bar.get_width()/2,
                yval,
                f"{int(yval)}", 
                ha="center", 
                va="bottom", 
                fontsize=9)
    plt.xlabel("Range")
    plt.ylabel("Frequency")
    plt.xticks(rotation=45, ha="right")
    plt.grid(alpha=0.5)
    plt.tight_layout()
    buf = io.BytesIO()
    fig.savefig(buf, format="png", dpi=200)
    plt.show()
    plt.close(fig)
    buf.seek(0)
    
    return Image(buf)

print(add_std_graph(cc_freq_table))
print(add_std_graph(hl_freq_table))
