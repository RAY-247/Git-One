import numpy as np
import pandas as pd
df = pd.DataFrame({
    "name": ["Asha", "Ravi", "Neha"],
    "course": ["BCA", "MCA", "BCA"],
    "marks": [82, 67, 91],
})
print(df)
print(np.max(df["marks"])) 
print(df.groupby("course")["marks"].mean()) 