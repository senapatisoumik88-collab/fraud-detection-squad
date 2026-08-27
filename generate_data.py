import random
import uuid
import numpy as np
import pandas as pd

# -----------------------------
# Configuration
# -----------------------------

NUM_USERS = 5000
NUM_TRANSACTIONS = 50000

random.seed(42)
np.random.seed(42)

CITIES = [
    "Kolkata",
    "Mumbai",
    "Delhi",
    "Bangalore",
    "Chennai",
    "Hyderabad",
    "Pune"
]

MERCHANT_CATEGORIES = [
    "Grocery",
    "Restaurant",
    "Electronics",
    "Travel",
    "Fuel",
    "Clothing",
    "Gaming",
    "Jewelry",
    "Online",
    "Utilities"
]

# -----------------------------
# Create users
# -----------------------------

users = {}

for i in range(NUM_USERS):

    user_id = f"U{i:05d}"

    users[user_id] = {
        "home_city": random.choice(CITIES),
        "account_age_days": random.randint(30, 2500),
        "avg_transaction": random.uniform(300, 5000),
        "usual_hour": random.randint(8, 22),
        "device_id": f"DEV{random.randint(10000, 99999)}"
    }

# -----------------------------
# Generate transactions
# -----------------------------

transactions = []

for i in range(NUM_TRANSACTIONS):

    user_id = random.choice(list(users.keys()))
    user = users[user_id]

    # Normal transaction
    amount = np.random.normal(
        user["avg_transaction"],
        user["avg_transaction"] * 0.30
    )

    amount = max(50, amount)

    merchant = random.choice(MERCHANT_CATEGORIES)

    hour = random.randint(7, 23)

    location = user["home_city"]

    device_id = user["device_id"]

    is_new_device = 0

    distance_from_home = random.uniform(0, 25)

    transactions_last_24h = random.randint(1, 6)

    fraud = 0
    fraud_type = "none"

    # -----------------------------
    # Inject fraud
    # -----------------------------

    if random.random() < 0.04:

        fraud = 1

        fraud_type = random.choice([
            "large_amount",
            "new_device",
            "unusual_location",
            "high_velocity",
            "impossible_travel",
            "account_takeover"
        ])

        # Large transaction
        if fraud_type == "large_amount":

            amount = user["avg_transaction"] * random.uniform(8, 20)

        # New device
        elif fraud_type == "new_device":

            device_id = f"NEWDEV{random.randint(100000, 999999)}"

            is_new_device = 1

            amount = user["avg_transaction"] * random.uniform(3, 10)

        # Unusual location
        elif fraud_type == "unusual_location":

            location = random.choice([
                city for city in CITIES
                if city != user["home_city"]
            ])

            distance_from_home = random.uniform(500, 2500)

            amount = user["avg_transaction"] * random.uniform(2, 8)

        # High transaction velocity
        elif fraud_type == "high_velocity":

            transactions_last_24h = random.randint(15, 50)

            amount = random.uniform(100, 1500)

        # Impossible travel
        elif fraud_type == "impossible_travel":

            location = random.choice(CITIES)

            distance_from_home = random.uniform(1000, 3000)

            hour = random.randint(0, 5)

            amount = user["avg_transaction"] * random.uniform(2, 10)

        # Account takeover
        elif fraud_type == "account_takeover":

            device_id = f"ATTACKDEV{random.randint(100000, 999999)}"

            is_new_device = 1

            location = random.choice(CITIES)

            distance_from_home = random.uniform(500, 3000)

            transactions_last_24h = random.randint(10, 40)

            amount = user["avg_transaction"] * random.uniform(5, 15)

    # -----------------------------
    # Create transaction
    # -----------------------------

    transaction = {

        "transaction_id":
            str(uuid.uuid4()),

        "user_id":
            user_id,

        "amount":
            round(amount, 2),

        "merchant_category":
            merchant,

        "hour":
            hour,

        "location":
            location,

        "device_id":
            device_id,

        "is_new_device":
            is_new_device,

        "distance_from_home_km":
            round(distance_from_home, 2),

        "transactions_last_24h":
            transactions_last_24h,

        "avg_user_transaction":
            round(user["avg_transaction"], 2),

        "account_age_days":
            user["account_age_days"],

        "is_fraud":
            fraud,

        "fraud_type":
            fraud_type
    }

    transactions.append(transaction)

# -----------------------------
# Create spreadsheet
# -----------------------------

df = pd.DataFrame(transactions)

# Shuffle rows
df = df.sample(
    frac=1,
    random_state=42
).reset_index(drop=True)

# Save CSV
df.to_csv(
    "transactions.csv",
    index=False
)

# -----------------------------
# Results
# -----------------------------

print("=" * 50)
print("FRAUD DETECTION SQUAD")
print("Transaction Dataset Generator")
print("=" * 50)

print(f"Total transactions : {len(df):,}")
print(f"Fraud transactions  : {df['is_fraud'].sum():,}")
print(
    f"Fraud rate          : "
    f"{df['is_fraud'].mean() * 100:.2f}%"
)

print("\nFraud types:")

print(
    df[df["is_fraud"] == 1]["fraud_type"]
    .value_counts()
)

print("\nFile created:")
print("transactions.csv")

print("\nFirst 5 transactions:")
print(df.head().to_string(index=False))

print("=" * 50)

