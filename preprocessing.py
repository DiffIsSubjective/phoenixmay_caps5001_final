"""
This is the preprocessing module for the final.
Linted at 91.7%.
"""

import pandas as pd
from sklearn.preprocessing import StandardScaler

drugs_df = pd.read_csv("drugs.csv")

def make_lower (df: pd.DataFrame):
    """
    This function converts all column names
    to lowercase for consistency.

    Input: pandas dataframe (df).

    Returns: df with lowercase columns.
    """
    df.columns = df.columns.str.lower()

    return df

# Dropping unneeded columns with keywords, so that
# later functions don't waste time iterating through
# columns I won't be using anyway.
# Gen AI used to learn how to drop columns based on
# keywords instead of manually dropping everything.

def keyword_dropper (df: pd.DataFrame, key: list):
    """
    This drops columns from a df based on keywords.

    Input: pandas dataframe (df), list of keywords.

    Returns: df with all columns containing those
    keywords dropped.
    """
    # Makes list of lowercase keywords
    lower_keywords = [k.lower() for k in key]
    # Iterates through columns, drops ones with keywords
    cols_to_drop = [col for col in df.columns 
        if any(k in str(col).lower() for k in lower_keywords)]
    # Returns df with dropped columns
    return df.drop(columns=cols_to_drop)



# STEP 1: clean up null values

def null_checker (df: pd.DataFrame):
    """
    Checks for null values in a dataframe.
    
    Input: pandas datadrame (df)
    
    Returns: print statement showing total of null values
    """
    null_vals = df.isna().sum().sum()
    return f"Total null values: {null_vals}"



# STEP 2: cleaning data

def strip_whitespace (col: pd.Series):
    """
    This function strips whitespaces from a column to
    keep everything standardized in case there are
    any extra whitespaces from data being input.
    
    Input: column from beans_df
    
    Returns: column with stripped whitespaces
    """

    stripped = col.str.strip()

    return stripped

# Check for duplicates. There should
# be only 1 row for each state/year combo.

def duplicate_check (df: pd.DataFrame):
    """
    This checks for duplicates within the dataset.
    Gen AI was used to discover the duplicated
    function.

    Input: pandas dataframe

    Returns: Total number of duplicate rows
    """
    num_duplicates = df.duplicated(subset=["State", "Year"]).sum()

    return num_duplicates

# Handle missing data

def missing_count (df: pd.DataFrame):
    """
    This function checks for common placeholders used
    for missing values.

    Input: pandas dataframe (df)

    Returns: Totals of each common placeholder found in dataframe
    """
    # Converts text to lowercase for consistency. Gen AI used to
    # determine how to do this for an entire df at once.
    lower_df = pd.DataFrame()
    str_cols = df.select_dtypes(include=['object', 'string']).columns
    lower_df[str_cols] = df[str_cols].apply(lambda col: col.str.lower())
    # Checks common placeholders for missing values
    question_mark = (lower_df == "?").sum().sum()
    missing = (lower_df == "missing").sum().sum()
    triple_dot = (lower_df == "...").sum().sum()
    na = (lower_df == "n/a").sum().sum()

    return f"?: {question_mark}, Missing: {missing}, Ellipsis: {triple_dot}, N/A: {na}"

# Upon inspecting the unique values in the state column, none
# have weird symbols, so their current format is acceptable.

# Remove outliers:
# Gen AI was used in making this
# function and to help understand
# the quartile functions in python.

def remove_outliers(df: pd.DataFrame, col: str):
    """
    This function uses the inter-quartile range
    approach to identify outliers and remove
    rows containing them from a df. It groups
    by state when calculating outliers so each
    state's distribution is treated on its own.

    Input: pandas dataframe (df), column name
    as string from which to remove outliers (col).

    Returns: dataframe with outliers from
    that column removed.
    """

    # Calculate Q1 and Q3 separately for each state
    # to ensure no state is totally removed
    Q1 = df.groupby("state")[col].transform("quantile", 0.25)
    Q3 = df.groupby("state")[col].transform("quantile", 0.75)

    # Calculate the interquartile range
    IQR = Q3 - Q1

    # Calculate the lower and upper boundaries
    lower_bound = Q1 - (1.5 * IQR)
    upper_bound = Q3 + (1.5 * IQR)

    # Keep rows that fall within their state's bounds
    df = df[
        (df[col] >= lower_bound) &
        (df[col] <= upper_bound)
    ].reset_index(drop=True)

    return df


# STEP 3: One-Hot Encoding

def onehot (df: pd.DataFrame, col: str):
    """
    This function performs one-hot encoding on categorical columns.

    input: the diamonds_df DataFrame (df) and the name of the column
    you wish to one-hot encode as a str (col).

    returns: dataframe with one-hot encoding.
    """
    hot = pd.get_dummies(df, columns=[col])

    return hot


# STEP 4: Convert cat to num
# No other categorical columns to convert.


# STEP 5: Standardization / Normalization

def standardize (df: pd.DataFrame):
    """
    Uses standard scaler to standardize data.
    This function does not apply standardization
    to the "year" or one-hot encoded state columns,
    since those values should be kept as-is.

    Input: pd dataframe (df)

    Returns: standardized dataframe
    """

    # Gets all cols with the word "state" and the "year" column
    cols_to_keep = [col for col in df.columns 
        if "state" in str(col).lower() or str(col).lower() == "year"]
    # Drops them so the datetime and one-hot columns aren't standardized
    df_drop = df.drop(columns=cols_to_keep)

    scaler = StandardScaler()
    st_df = scaler.fit_transform(df_drop)

    st_df = pd.DataFrame(st_df, columns=df_drop.columns, index=df_drop.index)
    # Adds year and state columns back
    st_df = pd.concat([df[cols_to_keep], st_df], axis=1).reindex(columns=df.columns)

    return st_df


# STEP 6: Deal with Multicollinearity

# All of the "totals" columns are just calculated
# with the population and rates, as confirmed by
# the website this dataset came from. So they will
# all be dropped to avoid redundancy/multicollinearity.


# FINAL STEP: Bringing it all together

# Note that the standardize function is NOT called here
# because I may want to use non-standardized values for
# some of the visuals or other things in the analysis.
# It will be called separately when needed.

def preprocess (df: pd.DataFrame):
    """
    This function calls all the prior helper
    functions so that preprocessing can be done
    in one action. In order to avoid having a
    hundred input variables, I used the columns
    and other values I knew I wanted in this function
    so it would be simple to call as a module.

    Input: pandas dataframe (df)

    Returns: preprocessed df
    """
    # Convert columns to lowercase
    df = make_lower(df)
    # Remove columns for non-marijuana drugs
    df = keyword_dropper(df, ["alcohol", "tobacco", "cocaine"])
    # Strip whitespace from the one str column
    df["state"] = strip_whitespace(df["state"])
    # Make state names lowercase for consistency
    df["state"] = df["state"].str.lower()
    df = remove_outliers(df, "rates.marijuana.new users.12-17")
    df = remove_outliers(df, "rates.marijuana.new users.18-25")
    df = remove_outliers(df, "rates.marijuana.new users.26+")
    # Copy state column for use in clustering later
    state_copy = df['state'].copy()
    # Converting years from int to datetime
    df["year"] = pd.to_datetime(df["year"], format="%Y")
    # One-hot encode the state column
    df = onehot(df, "state")
    # Drop total columns because of multicollinearity
    df = keyword_dropper(df, ["totals"])

    return state_copy, df
