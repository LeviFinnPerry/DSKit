import pandas as pd
import cleaning as cl 

data = pd.read_csv("diabetic_data.csv")

# Run through each function to check the result

cl.summarise_missing(data)

print(cl.drop_high_missing(data).shape)

df = cl.smart_impute(data)

print(cl.summarise_missing(df))

print(cl.drop_duplicates_report(df))

print(cl.standardise_columns(df).dtypes)