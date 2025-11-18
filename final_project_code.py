import pandas as pd
import numpy as np

#Prompts user for the file name
file_name = input("Enter the name of your CSV file (including .csv): ")

try:
    #Load the CSV file, treating empty strings and 'N/A' as NaN
    df = pd.read_csv(file_name, na_values=['', ' ', 'N/A'])

    #Strip whitespace from all string entries
    df = df.map(lambda x: x.strip() if isinstance(x, str) else x)

    #Replace any remaining empty strings or whitespace-only strings with NaN
    df.replace(r'^\s*$', np.nan, regex=True, inplace=True)

    #Drop rows with any missing values
    df_cleaned = df.dropna()

    #Save the cleaned data
    cleaned_file_name = "cleaned_" + file_name
    df_cleaned.to_csv(cleaned_file_name, index=False)

    print(f"Cleaned data saved to {cleaned_file_name}")

except FileNotFoundError:
    print("File not found. Please check the file name and try again.")
