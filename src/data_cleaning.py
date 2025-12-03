import pandas as pd

#loading data from the csv into a dataframe
def load_data(file_path: str) -> pd.DataFrame:
    return pd.read_csv(file_path)

#clean column names by stripping the whitespaces and coverting to lowercase
def clean_column_names(df: pd.DataFrame) -> pd.DataFrame:
    df.columns = df.columns.str.strip().str.lower()
    return df

#handle missing values by filling them with the mean of the column
def handle_missing_values(df: pd.DataFrame) -> pd.DataFrame:
    for column in df.select_dtypes(include=['float64', 'int64']).columns:
        df[column].fillna(df[column].mean(), inplace=True)
    return df

#remove rows with any invalid (NaN) values
def remove_invalid_rows(df: pd.DataFrame) -> pd.DataFrame:
    return df.dropna()

if __name__ == "__main__":
    raw_path = "data/raw/sales_data_raw.csv"
    cleaned_path = "data/processed/sales_data_clean.csv"

    df_raw = load_data(raw_path)
    df_clean = clean_column_names(df_raw)
    df_clean = handle_missing_values(df_clean)
    df_clean = remove_invalid_rows(df_clean)
    df_clean.to_csv(cleaned_path, index=False)
    print("Cleaning complete. First few rows:")
    print(df_clean.head())