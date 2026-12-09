"""this module creates data to be tracked by DVC"""

import os
import pandas as pd

data = {'name':['hrithik', 'alice', 'bob', 'maria', 'aoife'],
        'place': ['galway', 'porto', 'cork', 'dublin', 'limerick'],
        'age':[28, 32, 40, 50, 36]}

df = pd.DataFrame(data=data)


if __name__ == "__main__":

    data_dir = "data"
    os.makedirs("data", exist_ok=True)
    data_path = os.path.join(data_dir, "data.csv")
    df.to_csv(data_path)
