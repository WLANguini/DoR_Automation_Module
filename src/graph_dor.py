import pandas as pd
import numpy as np
import openpyxl
import io
import matplotlib.pyplot as plt
from openpyxl.drawing.image import Image


def add_std_graph(freq_table, title):
    fig = plt.figure(figsize = (7, 3.5))
    bars = plt.bar(freq_table["Range"], freq_table["Frequency"])
    
    max_val = freq_table["Frequency"].max()
    plt.ylim(0, max_val * 1.15)
    
    for bar in bars:
        yval = bar.get_height()
        plt.text(bar.get_x() + bar.get_width()/2,
                yval,
                f"{int(yval)}", 
                ha="center", 
                va="bottom", 
                fontsize=9)
    
    plt.title(title)
    plt.xlabel("Return Range")
    plt.ylabel("Frequency")
    plt.xticks(rotation=45, ha="right")
    plt.grid(alpha=0.5)
    plt.tight_layout()
    buf = io.BytesIO()
    fig.savefig(buf, format="png", dpi=150)
    plt.close(fig)
    buf.seek(0)
    
    img = Image(buf)
    scale = 0.45  
    img.width *= scale
    img.height *= scale
    
    return img
