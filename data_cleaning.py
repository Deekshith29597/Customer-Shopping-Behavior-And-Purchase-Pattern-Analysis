# Import libraries and load raw data
 import pandas as pd
 df = pd.read_csv("customer_shopping_behavior.csv")


# Understand the raw dataset
df.head()
df.sample(5)
df.tail()
df.shape
df.columns
df.info()
df.describe(include="all")
df.dtypes


# Check missing values
df.isnull().sum()

# Check and remove duplicate records
df.duplicated().sum()
df.drop_duplicates(inplace=True)

# Standardize column names
df.columns = df.columns.str.lower()
df.columns = df.columns.str.strip()
df.columns = df.columns.str.replace(" ", "_", regex=False)


# Renaming column
df = df.rename(columns = {'purchase_amount_(usd)' : "purchase_amount_usd"})
df.columns


# Handle missing values
df["review_rating"] = df.groupby('category')['review_rating'].transform(lambda x : x.fillna(x.median()))
df.isnull().sum()

# Check and standardize categorical values
# First, check unique values:
df["gender"].unique()
df["category"].unique()
df["season"].unique()
df["size"].unique()
df["payment_method"].unique()
df["shipping_type"].unique()
df["frequency_of_purchases"].unique()


# Standardize names:
df["category"] = df["category"].str.title()
df["gender"] = df["gender"].replace({
    "M": "Male",
    "F": "Female",
    "male": "Male",
    "female": "Female"
})


# Check numerical values and invalid records
df["age"].min()
df["age"].max()
df["purchase_amount_usd"].min()
df["purchase_amount_usd"].max()
df["review_rating"].min()
df["review_rating"].max()
df[df["age"] <= 0]
df[df["purchase_amount_usd"] <= 0]
df[df["review_rating"] < 1]
df[df["review_rating"] > 5]


# Check category counts
df["gender"].value_counts()
df["season"].value_counts()
df["subscription_status"].value_counts()
df["payment_method"].value_counts()
df["category"].value_counts()


# Create a new column – Age Group
df["age_group"] = pd.cut(
    df["age"],
    bins=[17, 25, 35, 45, 55, 65, 100],
    labels=["18-25", "26-35", "36-45",
            "46-55", "56-65", "66+"]
)
# pd.cut()  pandas function used to divide numerical values into groups
df[["age", "age_group"]].head(10)

# Filter records
df[df["age"] > 40]
df[df["purchase_amount_usd"] > 50]
df[df["gender"] == "Male"]
df[df["subscription_status"] == "Yes"]
df[
    (df["age"] > 30) &
    (df["purchase_amount_usd"] > 50)
]


# Sort data
df.sort_values("purchase_amount_usd",ascending=False)
df.sort_values("review_rating",ascending=False)


# Group data
df.groupby("category")["purchase_amount_usd"].mean()
df.groupby("category")["purchase_amount_usd"].sum()
df.groupby("gender")["customer_id"].count()


# Perform multiple aggregations
df.groupby("category").agg(
    Total_Customers=("customer_id", "count"),
    Total_Purchase=("purchase_amount_usd", "sum"),
    Average_Purchase=("purchase_amount_usd", "mean"),
    Average_Rating=("review_rating", "mean")

)

# Detect outliers using IQR
Q1 = df["purchase_amount_usd"].quantile(0.25)
Q3 = df["purchase_amount_usd"].quantile(0.75)
IQR = Q3 - Q1
lower = Q1 - 1.5 * IQR
upper = Q3 + 1.5 * IQR
df[
    (df["purchase_amount_usd"] < lower) |
    (df["purchase_amount_usd"] > upper)
]


# Create purchase frequency days
df["frequency_of_purchases"].unique()
frequent = {
     'Fortnightly' : 14,
     'Weekly' : 7,
     'Annually' :365,
     'Quarterly' : 90,
     'Bi-Weekly' : 14,
     'Monthly' : 30,
     'Every 3 Months' : 90
}
df['purchase_frequency_days'] = df['frequency_of_purchases'].map(frequent)
df[['purchase_frequency_days','frequency_of_purchases']]


# Check duplicate information
(df['discount_applied'] ==df['promo_code_used']).all()
df = df.drop("promo_code_used", axis=1)


# Convert purchase amount USD into INR
df["purchase_amount_inr"] = df['purchase_amount_usd'] * 93


# Final data validation
# Check total rows and columns
df.shape
# Check missing values
df.isnull().sum()
# Check duplicate rows
df.duplicated().sum()
# Check column names
df.columns
# Check data types
df.dtypes
# Statistical summary
df.describe()
# View first five records
df.head()
# View last five records
df.tail()


# Export the cleaned dataset
df.to_csv("Customer_Shopping_Behavior_Cleaned.csv",index=False)