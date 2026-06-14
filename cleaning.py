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
    for row in df[column]:
        row = row.strip().lower().replace(' ', '_')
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
    return df

def smart_impute(df):
    """Gets the median for numeric and mode for categorical
    Args:
        df (dataframe): dataframe to summarise.
    Returns:
        dataframe: dataframe with imputed values
    """
    df_new = new_copy(df)
    for col in df.columns:
        if df[col].isnumeric().all():
            df_new[col].fillna(df[col].median(), inplace=True)
        elif df[col].iscategorical().all():
            df_new[col].fillna(df[col].mode()[0], inplace=True)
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

def cast_dtypes(df):
    """Attempts to automatically set the dtypes depending on column structure
    Args:
        df (dataframe): dataframe.
    Returns:
        dataframe: dataframe with casted dtypes
    """
    df_new = new_copy(df)
    for col in df.columns:        
        if df[col].isnumeric().all():   # If the column is numeric, cast to numeric
            df_new[col] = df_new[col].astype(float)
        elif df[col].iscategorical().all(): # If the column is categorical, cast to category
            df_new[col] = df_new[col].astype('category')
        elif df[col].isdatetime().all(): # If the column is datetime, cast to datetime
            df_new[col] = pd.to_datetime(df_new[col])
        elif df[col].isstring().all():  # If the column is a string, cast to string
            df_new[col] = df_new[col].astype(str)
        elif df[col].isboolean().all():     # If the column is boolean, cast to boolean
            df_new[col] = df_new[col].astype(bool)
        elif df[col].dtype == 'object': # Else if the column is object, try to cast to numeric, if it fails, leave as object
            try:
                df_new[col] = pd.to_numeric(df_new[col])
            except:
                pass
    return df_new