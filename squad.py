import pandas as pd
import joblib

from rule_engine import evaluate_transaction


# ============================================================
# FRAUD DETECTION SQUAD
# ============================================================

print("=" * 65)
print("🛡️  FRAUD DETECTION SQUAD")
print("=" * 65)


# ============================================================
# Load ML model
# ============================================================

try:
    model = joblib.load("fraud_model.pkl")
    print("✅ ML model loaded")
except FileNotFoundError:
    print("❌ fraud_model.pkl not found!")
    print("Run: python3 ml_model.py")
    exit()


# ============================================================
# ML features
# ============================================================

FEATURES = [
    "amount",
    "hour",
    "is_new_device",
    "distance_from_home_km",
    "transactions_last_24h",
    "avg_user_transaction",
    "account_age_days"
]


# ============================================================
# SQUAD MEMBER 1
# Transaction Detective
# ============================================================

def transaction_detective(transaction):

    score = 0
    findings = []

    amount = transaction["amount"]
    average = transaction["avg_user_transaction"]

    if amount > average * 5:

        score += 30

        findings.append(
            f"Transaction is {amount / average:.1f}x "
            "the user's normal amount."
        )

    elif amount > average * 2:

        score += 15

        findings.append(
            "Transaction amount is significantly "
            "above the user's normal spending."
        )

    if amount > 50000:

        score += 15

        findings.append(
            "Transaction exceeds ₹50,000."
        )

    return score, findings


# ============================================================
# SQUAD MEMBER 2
# Behavior Analyst
# ============================================================

def behavior_analyst(transaction):

    score = 0
    findings = []

    if transaction["transactions_last_24h"] > 10:

        score += 30

        findings.append(
            f"High transaction velocity: "
            f"{transaction['transactions_last_24h']} "
            "transactions in 24 hours."
        )

    elif transaction["transactions_last_24h"] > 6:

        score += 15

        findings.append(
            "Transaction frequency is higher than normal."
        )

    if transaction["hour"] <= 4:

        score += 15

        findings.append(
            "Transaction occurred during unusual "
            "overnight hours."
        )

    return score, findings


# ============================================================
# SQUAD MEMBER 3
# Device Analyst
# ============================================================

def device_analyst(transaction):

    score = 0
    findings = []

    if transaction["is_new_device"] == 1:

        score += 30

        findings.append(
            "Transaction originated from a new device."
        )

    return score, findings


# ============================================================
# SQUAD MEMBER 4
# Location Analyst
# ============================================================

def location_analyst(transaction):

    score = 0
    findings = []

    distance = transaction["distance_from_home_km"]

    if distance > 1000:

        score += 30

        findings.append(
            f"Transaction is {distance:.0f} km "
            "from the user's normal location."
        )

    elif distance > 500:

        score += 20

        findings.append(
            f"Unusual location detected: "
            f"{distance:.0f} km from home."
        )

    elif distance > 100:

        score += 5

        findings.append(
            "Transaction is somewhat distant "
            "from the user's normal location."
        )

    return score, findings


# ============================================================
# SQUAD MEMBER 5
# Account Security Analyst
# ============================================================

def account_security_analyst(transaction):

    score = 0
    findings = []

    account_age = transaction["account_age_days"]

    if account_age < 30:

        score += 20

        findings.append(
            "Account is less than 30 days old."
        )

    if (
        transaction["is_new_device"] == 1
        and transaction["distance_from_home_km"] > 500
    ):

        score += 20

        findings.append(
            "New device combined with unusual location."
        )

    return score, findings


# ============================================================
# ML ANALYST
# ============================================================

def ml_analyst(transaction):

    input_data = pd.DataFrame([{
        feature: transaction[feature]
        for feature in FEATURES
    }])

    probability = model.predict_proba(input_data)[0][1]

    return probability


# ============================================================
# SQUAD DECISION ENGINE
# ============================================================

def investigate(transaction):

    print("\n")
    print("=" * 65)
    print("🚨 NEW TRANSACTION")
    print("=" * 65)

    print(
        f"Transaction ID : {transaction['transaction_id']}"
    )

    print(
        f"User ID        : {transaction['user_id']}"
    )

    print(
        f"Amount         : ₹{transaction['amount']:,.2f}"
    )

    print(
        f"Location       : {transaction['location']}"
    )

    print(
        f"Hour           : {transaction['hour']}:00"
    )

    # --------------------------------------------------------
    # Run squad
    # --------------------------------------------------------

    squad_results = {}

    # Transaction Detective
    score, findings = transaction_detective(transaction)

    squad_results["Transaction Detective"] = {
        "score": score,
        "findings": findings
    }

    # Behavior Analyst
    score, findings = behavior_analyst(transaction)

    squad_results["Behavior Analyst"] = {
        "score": score,
        "findings": findings
    }

    # Device Analyst
    score, findings = device_analyst(transaction)

    squad_results["Device Analyst"] = {
        "score": score,
        "findings": findings
    }

    # Location Analyst
    score, findings = location_analyst(transaction)

    squad_results["Location Analyst"] = {
        "score": score,
        "findings": findings
    }

    # Account Security Analyst
    score, findings = account_security_analyst(transaction)

    squad_results["Account Security"] = {
        "score": score,
        "findings": findings
    }

    # --------------------------------------------------------
    # ML prediction
    # --------------------------------------------------------

    ml_probability = ml_analyst(transaction)

    ml_score = ml_probability * 100

    # --------------------------------------------------------
    # Print squad investigation
    # --------------------------------------------------------

    print("\n🔎 SQUAD INVESTIGATION")
    print("-" * 65)

    total_rule_score = 0

    for agent, result in squad_results.items():

        agent_score = result["score"]

        total_rule_score += agent_score

        if agent_score >= 25:

            status = "🔴 HIGH"

        elif agent_score >= 10:

            status = "🟡 MEDIUM"

        else:

            status = "🟢 LOW"

        print(
            f"\n{agent}: {status}"
        )

        print(
            f"Risk points: {agent_score}"
        )

        for finding in result["findings"]:

            print(f"  ⚠️ {finding}")

    # --------------------------------------------------------
    # Calculate final risk
    # --------------------------------------------------------

    # Cap rule score

    rule_score = min(total_rule_score, 100)

    # Combine rules + ML

    final_score = (
        rule_score * 0.45
        +
        ml_score * 0.55
    )

    final_score = round(
        min(final_score, 100),
        2
    )

    # --------------------------------------------------------
    # Final decision
    # --------------------------------------------------------

    if final_score >= 70:

        decision = "🚫 BLOCK"

    elif final_score >= 40:

        decision = "⚠️ VERIFY"

    else:

        decision = "✅ APPROVE"

    # --------------------------------------------------------
    # Final report
    # --------------------------------------------------------

    print("\n")
    print("=" * 65)
    print("🧠 SQUAD CONSENSUS")
    print("=" * 65)

    print(
        f"\nRule Engine Score : {rule_score}/100"
    )

    print(
        f"ML Fraud Score    : {ml_score:.2f}/100"
    )

    print(
        f"Final Risk Score   : {final_score}/100"
    )

    print(
        f"\nFINAL DECISION: {decision}"
    )

    print("=" * 65)

    return {
        "transaction_id": transaction["transaction_id"],
        "rule_score": rule_score,
        "ml_score": round(ml_score, 2),
        "final_score": final_score,
        "decision": decision,
        "squad_results": squad_results
    }


# ============================================================
# TEST THE SQUAD
# ============================================================

if __name__ == "__main__":

    print("\n📂 Loading transactions...")

    df = pd.read_csv("transactions.csv")

    print(
        f"✅ Loaded {len(df):,} transactions"
    )

    # --------------------------------------------------------
    # Find a fraud transaction for demonstration
    # --------------------------------------------------------

    fraud_transactions = df[
        df["is_fraud"] == 1
    ]

    if len(fraud_transactions) > 0:

        test_transaction = fraud_transactions.iloc[0]

        print(
            "\n🎯 Testing with a known fraudulent transaction..."
        )

    else:

        test_transaction = df.iloc[0]

        print(
            "\n🎯 Testing with first transaction..."
        )

    # Run investigation

    result = investigate(test_transaction)

    print("\n")
    print("🎉 FRAUD INVESTIGATION COMPLETE")
