def clean_dataframe(df):
    # 1. Remove completely empty rows
    df = df.dropna(how="all")

    # 2. Fill missing values
    df = df.fillna("")

    # 3. Clean text columns
    for col in df.columns:
        if df[col].dtype == "object":
            df[col] = df[col].str.strip().str.lower()

    return df
