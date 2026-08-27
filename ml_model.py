import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, confusion_matrix
import joblib


# ==========================================
# FRAUD DETECTION SQUAD - ML MODEL
# ==========================================

print("=" * 60)
print("🛡️  FRAUD DETECTION SQUAD - ML MODEL")
print("=" * 60)


# ==========================================
# 1. Load transaction data
# ==========================================

print("\n📂 Loading transaction data...")

df = pd.read_csv("transactions.csv")

print(f"✅ Loaded {len(df):,} transactions")


# ==========================================
# 2. Select ML features
# ==========================================

features = [
    "amount",
    "hour",
    "is_new_device",
    "distance_from_home_km",
    "transactions_last_24h",
    "avg_user_transaction",
    "account_age_days"
]

target = "is_fraud"

X = df[features]
y = df[target]


# ==========================================
# 3. Split data
# ==========================================

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

print(f"🧪 Training data: {len(X_train):,}")
print(f"🧪 Testing data:  {len(X_test):,}")


# ==========================================
# 4. Create Random Forest model
# ==========================================

print("\n🤖 Creating AI fraud detection model...")

model = RandomForestClassifier(
    n_estimators=150,
    max_depth=12,
    min_samples_split=5,
    random_state=42,
    class_weight="balanced",
    n_jobs=-1
)


# ==========================================
# 5. Train model
# ==========================================

print("🧠 Training model...")

model.fit(X_train, y_train)

print("✅ Training complete!")


# ==========================================
# 6. Evaluate model
# ==========================================

print("\n📊 MODEL PERFORMANCE")
print("=" * 60)

predictions = model.predict(X_test)

print("\nClassification Report:\n")

print(
    classification_report(
        y_test,
        predictions,
        target_names=["Legitimate", "Fraud"]
    )
)

print("Confusion Matrix:\n")

print(
    confusion_matrix(
        y_test,
        predictions
    )
)


# ==========================================
# 7. Feature importance
# ==========================================

print("\n🔍 FEATURE IMPORTANCE")
print("=" * 60)

importance = pd.DataFrame({
    "feature": features,
    "importance": model.feature_importances_
})

importance = importance.sort_values(
    by="importance",
    ascending=False
)

for _, row in importance.iterrows():

    print(
        f"{row['feature']:30s} "
        f"{row['importance']:.3f}"
    )


# ==========================================
# 8. Save trained model
# ==========================================

joblib.dump(
    model,
    "fraud_model.pkl"
)

print("\n💾 Model saved as: fraud_model.pkl")


# ==========================================
# 9. Test a transaction
# ==========================================

print("\n🚨 LIVE TRANSACTION TEST")
print("=" * 60)

sample = pd.DataFrame([{

    "amount": 75000,

    "hour": 2,

    "is_new_device": 1,

    "distance_from_home_km": 1800,

    "transactions_last_24h": 18,

    "avg_user_transaction": 2500,

    "account_age_days": 600

}])


# Get fraud probability

probability = model.predict_proba(sample)[0][1]

risk_score = round(probability * 100, 2)


print("\nTransaction:")
print("Amount: ₹75,000")
print("Time: 02:00")
print("New Device: YES")
print("Distance: 1,800 km")
print("Transactions (24h): 18")


print(f"\n🤖 AI FRAUD PROBABILITY: {risk_score}%")


# ==========================================
# 10. Decision
# ==========================================

if risk_score >= 70:

    decision = "🚫 BLOCK"

elif risk_score >= 40:

    decision = "⚠️ VERIFY"

else:

    decision = "✅ APPROVE"


print(f"FINAL DECISION: {decision}")

print("\n" + "=" * 60)
print("✅ ML MODEL TEST COMPLETE")
print("=" * 60)
