#test code to read and write business and address data for city clients

import os 
import pandas as pd


businesses = "P:\\Planning\\jfinnegan\\Economic Development\\Data\\Businesses_2025.xlsx"
# businesses_csv = "P:\\Planning\\jfinnegan\\Economic Development\\Data\\Businesses_2025.csv"
# hville_biz_summary = "P:\\Planning\\jfinnegan\\Economic Development\\Data\\Hville_Businesses_2025.csv"


hville_biz = pd.DataFrame(pd.read_excel(businesses))

print(hville_biz.dtypes)
print(hville_biz.head(25))