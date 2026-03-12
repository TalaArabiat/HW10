import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

df= pd.read_excel("retail_sales.xlsx")

print(df.head())
df.info()
print(df.describe())

print(df.isnull().sum())
num_cols=df.select_dtypes(include=["float64","int64"]).columns
df[num_cols]=df[num_cols].fillna(df[num_cols].median())
# print(df.isnull().sum())
num_cols=df.select_dtypes(include=["str"]).columns
df[num_cols]=df[num_cols].fillna("Unknown")
# print(df.isnull().sum())

print(df.duplicated().sum())
df.drop_duplicates(inplace=True)
# print(df.duplicated().sum())

df["ProductCategory"]=df["ProductCategory"].str.capitalize()
df["City"]=df["City"].str.capitalize()
df["PaymentMethod"]=df["PaymentMethod"].str.capitalize()
df["StoreBranch"]=df["StoreBranch"].str.capitalize()

df["Gender"]=df["Gender"].replace({"M":"Male","F":"Female"})

df["Quantity"] = df["Quantity"].abs()
df["UnitPrice"] = df["UnitPrice"].abs()

df = df[(df["CustomerAge"] >= 10) & (df["CustomerAge"] <= 65)]

sns.histplot(df["CustomerAge"])
plt.show()

df.to_excel("retail_sales(1).xlsx", index=False)
df.info()
print(df.describe())