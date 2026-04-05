import pandas as pd
import os

os.makedirs("output", exist_ok=True)

base_path = "data/ecommerce_dataset/"

# Load data
users = pd.read_csv(base_path + "users.csv")
orders = pd.read_csv(base_path + "orders.csv")
order_items = pd.read_csv(base_path + "order_items.csv")
products = pd.read_csv(base_path + "products.csv")

# Debug shapes
print("Users:", users.shape)
print("Orders:", orders.shape)
print("Order Items:", order_items.shape)
print("Products:", products.shape)

# Fix column names
users.columns = users.columns.str.strip().str.lower()
orders.columns = orders.columns.str.strip().str.lower()
order_items.columns = order_items.columns.str.strip().str.lower()
products.columns = products.columns.str.strip().str.lower()

# Fix data types (VERY IMPORTANT)
users['user_id'] = users['user_id'].astype(str)
orders['user_id'] = orders['user_id'].astype(str)

orders['order_id'] = orders['order_id'].astype(str)
order_items['order_id'] = order_items['order_id'].astype(str)

order_items['product_id'] = order_items['product_id'].astype(str)
products['product_id'] = products['product_id'].astype(str)

# Merge step-by-step
df = orders.merge(users, on="user_id", how="left")
print("After users merge:", len(df))

df = df.merge(order_items, on="order_id", how="left")
print("After order_items merge:", len(df))

df = df.merge(products, on="product_id", how="left")
print("After products merge:", len(df))

# Preview data
print(df.head())
# Preview data
print(df.head())

# ---------------- CLEANING ----------------
print("\nInitial rows:", len(df))

# Remove duplicates
df.drop_duplicates(inplace=True)

# Fix text columns
for col in df.select_dtypes(include='object'):
    df[col] = df[col].str.strip().str.lower()

# Convert dates
df['order_date'] = pd.to_datetime(df['order_date'], errors='coerce')
df['signup_date'] = pd.to_datetime(df['signup_date'], errors='coerce')

# Fix column names issue
df.rename(columns={"user_id_x": "user_id"}, inplace=True)
df.drop(columns=["user_id_y"], inplace=True)

print("Final rows:", len(df))

# ---------------- DATA QUALITY REPORT ----------------
print("\n📊 DATA QUALITY REPORT")
print("Missing values:\n", df.isnull().sum())
print("Duplicate rows:", df.duplicated().sum())

# ---------------- SAVE ----------------
df.to_csv("output/final_cleaned_data.csv", index=False)

print("✅ Final file saved successfully!")



