# Data cleaning
def summarise_missing(df):
    """Summarises missing values in the dataframe.
    Args:
        df (dataframe): dataframe to summarise.
    """
    # For each column give the missing count, % missing and dtype
    
def drop_high_missing(df, threshold=0.4):
    """Drops columns above a missingness threshold.
    Args:
        df (dataframe): dataframe.
        threshold (float, optional): missingness threshold. Defaults to 0.4.
    Returns:
        dataframe: dataframe without columns with high missing.
    """
    return df

def smart_impute(df):
    """Gets the median for numeric and mode for categorical
    Args:
        df (dataframe): dataframe to summarise.
    Returns:
        dataframe: dataframe with imputed values
    """
    return df

def standardise_columns(df):
    """Standardises case, whitespace and spaces with underscores
    Args:
        df (dataframe): dataframe.
    Returns:
        dataframe: dataframe with standardised text
    """
    return df

def replace_placeholders(df, placeholders=['?', 'NA', 'N/A', '']):
    """Replaces placeholder null values with actual NA values
    Args:
        df (dataframe): dataframe.
        placeholders (list, optional): values to make NA. Defaults to ['?', 'NA', 'N/A', ''].
    Returns:
        dataframe: dataframe with true nulls
    """
    return df

def drop_duplicates_report(df, subset=None):
    """Drops duplicates and prints how many were removed
    Args:
        df (dataframe): dataframe.
        subset (col, optional): Selected column for finding duplicates. Defaults to None.
    Returns:
        dataframe: dataframe without duplicates
    """
    return df

def cast_dtypes(df):
    """Attempts to automatically set the dtypes depending on column structure
    Args:
        df (dataframe): dataframe.
    Returns:
        dataframe: dataframe with casted dtypes
    """
    return df