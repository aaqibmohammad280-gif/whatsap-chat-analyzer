import pandas as pd
import re
def preprocess(data):
    pattern = r"(\d{2}\/\d{2}\/\d{2}),\s(\d{1,2}:\d{2}\s?(?:am|pm)) - (.+?): (.+)"
    matches = re.findall(pattern, data)
    messages = [d[3] for d in matches]
    datetime = [f"{d[0]} {d[1]}" for d in matches]
    users = [m[2] for m in matches]
    df = pd.DataFrame({"messages": messages, "datetime": datetime, "user": users})
    df["datetime"] = pd.to_datetime(df["datetime"],format="%d/%m/%y %I:%M %p")
    df["messages"] = df["messages"].astype(str)
    df["year"] = df["datetime"].dt.year
    df["month"] = df["datetime"].dt.month_name()
    df["date"] = df["datetime"].dt.day
    df["hour"] = df["datetime"].dt.hour
    df["minute"] = df["datetime"].dt.minute
    df.head()
    return df
