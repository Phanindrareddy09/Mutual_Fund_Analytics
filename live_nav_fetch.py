# live_nav_fetch.py - Fetch Live NAV for 5 Funds
import pandas as pd
import requests

# 5 Funds Scheme Codes
funds = {
    120503: "HDFC Flexi Cap Fund",
    118825: "SBI Bluechip Fund",
    120716: "Nippon India Small Cap Fund",
    119551: "Axis Midcap Fund",
    122639: "Parag Parikh Flexi Cap Fund"
}

url = "https://www.amfiindia.com/spages/NAVAll.txt"
response = requests.get(url)

lines = response.text.splitlines()
data = []
for line in lines:
    parts = line.split(";")
    if len(parts) == 6 and parts[0].isdigit():
        code = int(parts[0])
        if code in funds:
            data.append([code, funds[code], parts[2], parts[3], parts[4]])

columns = ["Scheme Code", "Scheme Name", "ISIN", "NAV", "Date"]
df = pd.DataFrame(data, columns=columns)
print(df)
df.to_csv("live_nav_5_funds.csv", index=False)
print("Live NAV Saved Successfully")
