import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np
import scipy

# Transform dictionary into data frame
df = pd.DataFrame()

# Reading data
df = pd.read_csv()

# Take a quick look at data frame
print(df.head())
df.info()

# Check data types
df.dtypes

# Check the dimensional information of the data (number of rows and columns)
df.shape
df.shape[0]     # Returns the number of rows
df.shape[1]     # Returns the number of columns (only for DataFrames)

# Count the number of unique values
df['column'].nunique(dropna=True)

# Get a list/array of unique values
df['column'].unique()

# Rename columns
df.rename(mapper=None, index=None, columns=None, axis=None, copy=True, inplace=False, level=None, errors='ignore')
df.rename(columns={'Old1':'New1', 'Old2':'New2'})

# Count the number of occurrences for each unique value
df["column"].value_counts()

# Filter by a condition
df_1 = df[df["column1"] == "column01"]

# Filter by multiple conditions
df_2 = df[(df["column1"] == "column01") & (df["column2"] == "column02")]

# Subset observations (rows)
df.iloc[]
df.loc[]
df_column = df.set_index("column")

# Sort by one column
df.sort_values(
    by = "column",     # Which column to sort by (column name or list of column names)
    axis=0,            # 0=Sort by row, 1=Sort by column (default: 0)
    ascending=True,    # True=ascending, False=descending
    inplace=False,     # True=Modifies the original df, False=Returns a new df
)

# Sort by multiple column
df.sort_values(
    by = ["col1", "col2","col3"],
    axis=0,
    ascending=[True, True, False],
    inplace=False,
)

# Return the index label of the maximum value
df["column"].idxmax(
    axis=0,
    skipna=True
)
df.loc[df["column"].idxmax()]

df["column"].argmax()
df.iloc[df["column"].argmax()]

# Restore the index to a regular column and reset it to the default integer index
df.reset_index(
    drop=False,       # True=Discard original index, False=Keep as a column)
    inplace=False,
)

# Convert to datetime
pd.to_datetime(
    arg,                   # Data to be converted
    format=None,           # Specify the input format (e.g., “%Y-%m-%d”)
    errors='raise'
)
# Can automatically identify examples
pd.to_datetime("2023-01-15")
# Common format codes:
# %Y - Four-digit year (2023)
# %y - Two-digit year (23)
# %m - Two-digit month (01-12)
# %d - Two-digit date (01-31)
# %H - Hour in 24-hour format (00-23)
# %I - 12-hour hour (01-12)
# %M - Minutes (00-59)
# %S - Seconds (00-59)
# %p - AM/PM
# %b - Month abbreviation (Jan, Feb...)
# %B - Full month name (January, February...)
# errors=‘raise’ (default) → Raise an error immediately upon encountering an error
# errors=‘coerce’ → Unparseable values are converted to NaT (Not a Time)
# errors=‘ignore’ → Unparseable values remain unchanged (no conversion)

# Extract or manipulate individual components of a date and time
# Only when datetime64[ns]
df["Date"].dt.
# .dt.year        Extract the year
# .dt.month       Extract the month (1-12)
# .dt.day         Extract the day (1-31)
# .dt.hour        Extract the hour (0-23)
# .dt.minute      Extract the minute (0-59)
# .dt.second      Extract the second (0-59)
# .dt.to_period("M") Converts each datetime into a monthly period (e.g. 2021-01-01 -> 2021-01)

# Group by one or more columns and perform calculations or operations on each group
df.groupby('group_col')['calculation_col'].aggfunc()
df.groupby(['group_col1', 'group_col2'])['calculation_col'].aggfunc()
# aggfunc(): sum(), mean(), count(), max(), min(), std(), var()

# Method chaining
df.groupby('group_col')['calculation_col'].aggfunc().sort_values()

# Use reset_index() to return a normal column for the calculation result above
df.groupby('group_col')['calculation_col'].aggfunc().reset_index(name="new_col")

# Use agg() for multiple summarize
df.groupby('group_col')['calculation_col'].agg(["count","sum","mean","max"])

# Countplot for categorical variables
sns.countplot(
    data=None,
    x=None,
    y=None,              # Choose either x or y
    hue=None,
    order=None,
    hue_order=None,
    color=None,
    palette=None,
    saturation=0.75,
    ax=None,
    **kwargs
)

# Barplot for displaying the central tendency of numerical variables
sns.barplot(
    data=None,
    x=None,              # Category variable on the x-axis
    y=None,              # Numerical variable on the y-axis
    hue=None,
    estimator='mean',    # Aggregation function (default: mean)
    ci=95,
    n_boot=1000,
    order=None,
    hue_order=None,
    color=None,
    palette=None,
    saturation=0.75,
    errorbar = ("ci", 95), # errorbar = None
    errcolor='.26',
    errwidth=None,
    capsize=None,
    ax=None,
    **kwargs
)

# Set multiple attributes for a plot at once
ax = sns.barplot(data=df, x="col1", y="col2")
ax.set(
    title = "",
    xlabel = "",
    ylabel = "",
    xlim = (),
    ylim = ()
)

# Melt multiple columns into two columns:
# one for variable names and one for variable values.
df.melt(
    id_vars=None,        # Constant columns (identifiers)
    value_vars=None,     # Columns to melt (value variables) (e.g. ["col1","col2"]
    var_name=None,       # Name for new variable column
    value_name='value',  # Name for new value column
    col_level=None,
    ignore_index=True
)

# Barplot for two numeric summarizes for the same categories (after melt df)
sns.barplot(df, x="cate_col", y="num_col", hue="col_var_name")

# Visualize the distribution of numerical variables (histogram)
sns.histplot(
    data=None,
    x=None,               # Numerical Variable
    y=None,               # Rarely used
    hue=None,
    stat='count',         # 'count', 'frequency', 'density', 'probability'
    bins='auto',
    binwidth=None,
    binrange=None,
    discrete=None,
    cumulative=False,
    fill=True,            # Fill with color
    palette=None,
    hue_order=None,
    hue_norm=None,
    color=None,
    log_scale=None,
    legend=True,
    ax=None,
    **kwargs
)

# Summarizes the distribution of a numeric variable (boxplot)
sns.boxplot(
    x=None,           # Categorical variable
    y=None,           # Numerical variable
    hue=None,
    data=None,
    order=None,
    orient=None,      # "v"=vertical(default), "h"=horizontal
    color=None,
    palette=None,
    width=0.8,
    dodge=True,
    fliersize=5,
    linewidth=None,
    whis=1.5,
    ax=None,
    **kwargs
)

# Calculate the quantiles of the dataset
q1, median, q3 = df["num_col"].quantile([0.25, 0.50, 0.75])
# Lower and upper thresholds for boxplot
iqr = q3 - q1
lt = q1 - 1.5 * iqr
ut = q3 + 1.5 * iqr
# Lower and upper whisker and outliers for boxplot
lower_whisker = df.loc[df["num_col"] >= lt, "num_col"].min()
upper_whisker = df.loc[df["num_col"] <= ut, "num_col"].max()
outliers = df.loc[(df["num_col"] < lt) | (df["num_col"] > ut), "num_col"]

# Visualize relationship between 2 quantitative variables (scatter plot)
sns.scatterplot(
    data=None,
    x=None,
    y=None,
    hue=None,
    size=None,
    style=None,
    palette=None,
    size_norm=None,
    alpha=None,
    legend='auto',
    ax=None
)

# Add or edit a legend on a plot
ax.legend(
    loc = "best",
    bbox_to_anchor = (x,y),
    title = None,
    fontsize = 10,
    borderaxespad = 0.5        # Spacing between the legend and the axes
)
plt.legend()
# loc = ("best", "upper right", "upper left", "lower right", "lower left",
#        "center", "right", "left", "upper center", "lower center")

# Relationship of a quantitative variable across time
sns.lineplot(
    data=None,
    x=None,             # Time(date)
    y=None,             # Quantitative variable
    hue=None,
    size=None,
    style=None,
    estimator='mean',
    ci=95,
    sort=True,
    legend='auto',
    **kwargs
)

# Create a new graphics window or activate an existing one
plt.figure(
    figsize=None,         # (width, height)
    dpi=None,
    facecolor=None,
    edgecolor=None,
    frameon=True,
    clear=False,          # Clear existing graphics?
    **kwargs
)
# Auto-adjust layout
plt.tight_layout()
# Display all created graphics windows
plt.show()

# Convert vertical data to horizontal format (pivot table)
df.pivot(index=None, columns=None, values=None)
# index: Specifies the column to be used as the row index for the new DataFrame
# columns: Specifies the column to be used as the column headers for the new DataFrame
# values: Specifies the column to be used to populate the values in the new DataFrame

# Relationship of two qualitative variables over one quantative variable
sns.heatmap(
    data,
    vmin=None,             # The minimum and maximum values of the color bar
    vmax=None,
    cmap=None,             # Color mapping
    center=None,
    robust=False,
    annot=None,            # Whether to display the value in the cell (True/False)
    **kwargs
)

# Summarization tips:
# Use counts vs percent/proportion depending on what you want to emphasize.
# Consider log scales when data span orders of magnitude.
# Use aggregation (daily → monthly) to highlight patterns.