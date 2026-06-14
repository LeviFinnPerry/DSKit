# Imports
import pandas as pd 
import numpy as np

# Helping functions
def new_copy(df):
    """Returns a new copy of the dataframe
    Args:
        df (dataframe): dataframe
    Returns:
        dataframe: copy of the dataframe
    """
    return df.copy()

def standardise(df, column):
    """Standardises the text and column names
    Args:
        df (dataframe): dataframe
        column (col): column to standardise
    Returns:
        dataframe: copy of the dataframe with standardised column
    """
    df_new = new_copy(df)
    df_new[column] = standardise_text(df, column)
    df_new[column] = standardise_name(df, column)
    return df_new[column]

def standardise_text(df, column):
    """Standardises the text in column by stripping whitespace, converting to lowercase and replacing spaces with underscores
    Args:
        df (dataframe): dataframe
        column (col): column to standardise
    Returns:
        dataframe: copy of the dataframe with standardised text in the column
    """
    df_new = new_copy(df)
    df_new[column] = df_new[column].astype(str).str.strip().str.lower().str.replace(' ', '_')
    return df_new[column]
    
def standardise_name(df, column):
    """Standardises the column name by stripping whitespace, converting to lowercase and replacing spaces with underscores
    Args:
        df (dataframe): dataframe
        column (col): column name to standardise
    Returns:
        dataframe: copy of the dataframe with standardised column name
    """
    df_new = new_copy(df)
    df_new[column] = df_new[column].str.strip().str.lower().str.replace(' ', '_')
    return df_new[column]

# Data cleaning
def summarise_missing(df):
    """Summarises missing values in the dataframe.
    Args:
        df (dataframe): dataframe to summarise.
    """
    # For each column give the missing count, % missing and dtype
    df_missing = pd.DataFrame(df.isnull().sum(), columns=['missing_count'])
    df_missing['missing_pct'] = df_missing['missing_count'] / len(df)
    df_missing['dtype'] = df.dtypes
    print(df_missing)
    
def drop_high_missing(df, threshold=0.4):
    """Drops columns above a missingness threshold.
    Args:
        df (dataframe): dataframe.
        threshold (float, optional): missingness threshold. Defaults to 0.4.
    Returns:
        dataframe: dataframe without columns with high missing.
    """
    df_new = new_copy(df)
    for col in df.columns:
        missing_pct = df[col].isnull().sum() / len(df)
        if missing_pct > threshold:
            df_new.drop(col, axis=1, inplace=True)
    return df_new

def smart_impute(df):
    """Gets the median for numeric and mode for categorical
    Args:
        df (dataframe): dataframe to summarise.
    Returns:
        dataframe: dataframe with imputed values
    """
    df_new = new_copy(df)
    for col in df.columns:
        if pd.api.types.is_numeric_dtype(df[col]):
            df_new[col] = df_new[col].fillna(df[col].median())
        elif pd.api.types.is_string_dtype(df[col]):
            df_new[col] = df_new[col].fillna(df[col].mode()[0])
    return df_new

def standardise_columns(df):
    """Standardises case, whitespace and spaces with underscores
    Args:
        df (dataframe): dataframe.
    Returns:
        dataframe: dataframe with standardised text
    """
    df_new = new_copy(df)
    for col in df.columns:
        df_new[col] = standardise_text(df, col)
    return df_new

def replace_placeholders(df, placeholders=['?', 'NA', 'N/A', '']):
    """Replaces placeholder null values with actual NA values
    Args:
        df (dataframe): dataframe.
        placeholders (list, optional): values to make NA. Defaults to ['?', 'NA', 'N/A', ''].
    Returns:
        dataframe: dataframe with true nulls
    """
    new_df = new_copy(df)
    for ph in placeholders:
        new_df.replace(ph, np.nan, inplace=True)
    return new_df

def drop_duplicates_report(df, subset=None):
    """Drops duplicates and prints how many were removed
    Args:
        df (dataframe): dataframe.
        subset (col, optional): Selected column for finding duplicates. Defaults to None.
    Returns:
        dataframe: dataframe without duplicates
    """
    df_new = new_copy(df)
    before = len(df_new)
    if subset:
        df_new.drop_duplicates(subset=subset, inplace=True)
    else:
        df_new.drop_duplicates(inplace=True)
    after = len(df_new)
    print(f'Dropped {before - after} duplicates')
    return df_new
