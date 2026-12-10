import pandas as pd
import numpy as np
import openpyxl
import io
import matplotlib.pyplot as plt
from openpyxl.drawing.image import Image


def add_std_graph(freq_table):
    fig = plt.figure(figsize = (7, 3.5))
    bars = plt.bar(freq_table["Range"], freq_table["Frequency"])
    for bar in bars:
        yval = bar.get_height()
        plt.text(bar.get_x() + bar.get_width()/2,
                yval,
                f"{int(yval)}", 
                ha="center", 
                va="bottom", 
                fontsize=9)
    plt.xlabel("Return Range")
    plt.ylabel("Frequency")
    plt.xticks(rotation=45, ha="right")
    plt.grid(alpha=0.5)
    plt.tight_layout()
    buf = io.BytesIO()
    fig.savefig(buf, format="png", dpi=150)
    plt.close(fig)
    buf.seek(0)
    
    return Image(buf)

