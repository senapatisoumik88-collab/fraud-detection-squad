import pandas as pd


def evaluate_transaction(transaction):
    """
    Evaluate one transaction using fraud detection rules.
    Returns risk score, decision, and explanations.
    """

    score = 0
    alerts = []

    # -----------------------------
    # Rule 1: Large transaction
    # -----------------------------

    if transaction["amount"] > transaction["avg_user_transaction"] * 5:

        score += 25

        alerts.append({
            "rule": "Large Amount",
            "points": 25,
            "message": (
                "Transaction amount is more than "
                "5x the user's normal transaction."
            )
        })

    # -----------------------------
    # Rule 2: New device
    # -----------------------------

    if transaction["is_new_device"] == 1:

        score += 20

        alerts.append({
            "rule": "New Device",
            "points": 20,
            "message": "Transaction came from a new device."
        })

    # -----------------------------
    # Rule 3: Unusual location
    # -----------------------------

    if transaction["distance_from_home_km"] > 500:

        score += 20

        alerts.append({
            "rule": "Unusual Location",
            "points": 20,
            "message": (
                "Transaction occurred more than "
                "500 km from the user's usual location."
            )
        })

    # -----------------------------
    # Rule 4: High transaction velocity
    # -----------------------------

    if transaction["transactions_last_24h"] > 10:

        score += 20

        alerts.append({
            "rule": "High Velocity",
            "points": 20,
            "message": (
                "Unusually high number of transactions "
                "in the last 24 hours."
            )
        })

    # -----------------------------
    # Rule 5: Suspicious time
    # -----------------------------

    if transaction["hour"] <= 4:

        score += 10

        alerts.append({
            "rule": "Unusual Time",
            "points": 10,
            "message": (
                "Transaction occurred during a "
                "high-risk overnight period."
            )
        })

    # -----------------------------
    # Rule 6: Very large amount
    # -----------------------------

    if transaction["amount"] > 50000:

        score += 15

        alerts.append({
            "rule": "Very Large Transaction",
            "points": 15,
            "message": "Transaction exceeds ₹50,000."
        })

    # -----------------------------
    # Cap score at 100
    # -----------------------------

    score = min(score, 100)

    # -----------------------------
    # Decision
    # -----------------------------

    if score >= 70:

        decision = "BLOCK"

    elif score >= 40:

        decision = "VERIFY"

    else:

        decision = "APPROVE"

    return {
        "risk_score": score,
        "decision": decision,
        "alerts": alerts
    }


# ==========================================
# Test the rule engine using CSV
# ==========================================

if __name__ == "__main__":

    df = pd.read_csv("transactions.csv")

    print("\nFRAUD DETECTION SQUAD")
    print("RULE ENGINE TEST")
    print("=" * 60)

    # Test first 10 transactions

    for index, row in df.head(10).iterrows():

        result = evaluate_transaction(row)

        print("\nTransaction:", row["transaction_id"])
        print("Amount: ₹", row["amount"])
        print("Risk Score:", result["risk_score"])
        print("Decision:", result["decision"])

        if result["alerts"]:

            print("Alerts:")

            for alert in result["alerts"]:

                print(
                    f"  ⚠ {alert['rule']} "
                    f"(+{alert['points']})"
                )

                print(
                    f"    {alert['message']}"
                )

        else:

            print("No suspicious signals.")

        print("-" * 60)
