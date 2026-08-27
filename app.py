import time
import pandas as pd
import streamlit as st

from squad import investigate


# ============================================================
# PAGE CONFIG
# ============================================================

st.set_page_config(
    page_title="AVENGERS | Fraud Defense",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ============================================================
# AVENGERS THEME CSS
# ============================================================

st.markdown("""
<style>

.stApp {
    background:
        radial-gradient(circle at top, #18233d 0%, #080b14 45%, #030509 100%);
    color: white;
}

.block-container {
    padding-top: 1.5rem;
    padding-bottom: 2rem;
    max-width: 1500px;
}

/* Main title */

.avengers-title {
    text-align: center;
    font-size: 52px;
    font-weight: 900;
    letter-spacing: 5px;
    color: #e63946;
    text-shadow:
        0 0 10px #e63946,
        0 0 25px #e63946;
}

.avengers-subtitle {
    text-align: center;
    font-size: 18px;
    color: #9ca3af;
    letter-spacing: 3px;
    margin-bottom: 20px;
}

/* Cards */

.hero-card {
    background: linear-gradient(
        145deg,
        rgba(30, 41, 59, 0.95),
        rgba(8, 15, 30, 0.95)
    );

    border: 1px solid #334155;
    border-radius: 15px;
    padding: 20px;
    margin-bottom: 15px;

    box-shadow:
        0 0 20px rgba(0, 0, 0, 0.35);
}

.hero-name {
    font-size: 22px;
    font-weight: 800;
    color: #f8fafc;
}

.hero-role {
    color: #94a3b8;
    font-size: 13px;
    text-transform: uppercase;
    letter-spacing: 2px;
}

/* Risk */

.high {
    color: #ff304f;
    font-size: 42px;
    font-weight: 900;
    text-shadow: 0 0 15px #ff304f;
}

.medium {
    color: #fbbf24;
    font-size: 42px;
    font-weight: 900;
    text-shadow: 0 0 15px #fbbf24;
}

.low {
    color: #22c55e;
    font-size: 42px;
    font-weight: 900;
    text-shadow: 0 0 15px #22c55e;
}

/* Decision */

.blocked {
    text-align: center;
    background: linear-gradient(
        90deg,
        #450a0a,
        #991b1b,
        #450a0a
    );

    border: 2px solid #ef4444;
    border-radius: 15px;
    padding: 25px;
    font-size: 32px;
    font-weight: 900;
    color: white;

    box-shadow: 0 0 30px rgba(239, 68, 68, 0.5);
}

.verify {
    text-align: center;
    background: linear-gradient(
        90deg,
        #451a03,
        #b45309,
        #451a03
    );

    border: 2px solid #f59e0b;
    border-radius: 15px;
    padding: 25px;
    font-size: 30px;
    font-weight: 900;
}

.approved {
    text-align: center;
    background: linear-gradient(
        90deg,
        #052e16,
        #15803d,
        #052e16
    );

    border: 2px solid #22c55e;
    border-radius: 15px;
    padding: 25px;
    font-size: 30px;
    font-weight: 900;
}

/* Section */

.section-title {
    font-size: 28px;
    font-weight: 800;
    color: #f8fafc;
    margin-top: 20px;
}

/* Buttons */

.stButton > button {
    background: linear-gradient(
        90deg,
        #b91c1c,
        #ef4444
    );

    color: white;
    border: none;
    border-radius: 10px;
    font-weight: 800;
    height: 50px;

    box-shadow:
        0 0 15px rgba(239, 68, 68, 0.35);
}

.stButton > button:hover {
    background: linear-gradient(
        90deg,
        #dc2626,
        #f87171
    );

    box-shadow:
        0 0 25px rgba(239, 68, 68, 0.7);
}

/* Sidebar */

[data-testid="stSidebar"] {
    background: #050914;
    border-right: 1px solid #1e293b;
}

</style>
""", unsafe_allow_html=True)


# ============================================================
# HEADER
# ============================================================

st.markdown(
    '<div class="avengers-title">⚡ AVENGERS</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="avengers-subtitle">'
    'FRAUD DEFENSE INITIATIVE'
    '</div>',
    unsafe_allow_html=True
)

st.divider()


# ============================================================
# LOAD DATA
# ============================================================

@st.cache_data
def load_data():

    return pd.read_csv("transactions.csv")


df = load_data()


# ============================================================
# SESSION STATE
# ============================================================

if "history" not in st.session_state:
    st.session_state.history = []

if "transaction_index" not in st.session_state:
    st.session_state.transaction_index = 0


# ============================================================
# SIDEBAR
# ============================================================

st.sidebar.markdown(
    "## 🛡️ AVENGERS HQ"
)

st.sidebar.caption(
    "Real-Time Fraud Defense System"
)

st.sidebar.divider()

auto_mode = st.sidebar.toggle(
    "⚡ Activate Auto Defense"
)

speed = st.sidebar.slider(
    "Attack Detection Speed",
    1,
    5,
    2
)

st.sidebar.divider()

st.sidebar.markdown("### SYSTEM STATUS")

st.sidebar.success("🟢 AI SYSTEM ONLINE")

st.sidebar.write(
    f"Transactions: **{len(df):,}**"
)

st.sidebar.write(
    f"Known Fraud: **{df['is_fraud'].sum():,}**"
)

st.sidebar.divider()

st.sidebar.markdown(
    """
### 🦸 SQUAD

🦾 Iron Man — ML  
🕷️ Spider-Man — Behavior  
⚡ Thor — Transaction  
🏹 Hawkeye — Device  
🧙 Doctor Strange — Location  
🛡️ Captain America — Rules  
🧠 Nick Fury — Commander
"""
)


# ============================================================
# STATISTICS
# ============================================================

history = st.session_state.history

total = len(history)

blocked = sum(
    1 for x in history
    if "BLOCK" in x["decision"]
)

verify = sum(
    1 for x in history
    if "VERIFY" in x["decision"]
)

approved = sum(
    1 for x in history
    if "APPROVE" in x["decision"]
)


col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "⚡ TRANSACTIONS",
        total
    )

with col2:
    st.metric(
        "🚫 BLOCKED",
        blocked
    )

with col3:
    st.metric(
        "⚠️ VERIFY",
        verify
    )

with col4:
    st.metric(
        "✅ APPROVED",
        approved
    )


# ============================================================
# TRANSACTION PROCESSOR
# ============================================================

def process_transaction():

    if (
        st.session_state.transaction_index
        >= len(df)
    ):
        st.session_state.transaction_index = 0

    transaction = df.iloc[
        st.session_state.transaction_index
    ]

    st.session_state.transaction_index += 1

    result = investigate(transaction)

    result["transaction"] = transaction

    st.session_state.history.insert(
        0,
        result
    )

    st.session_state.history = (
        st.session_state.history[:20]
    )


# ============================================================
# CONTROL BUTTON
# ============================================================

st.markdown(
    '<div class="section-title">'
    '🚨 THREAT MONITOR'
    '</div>',
    unsafe_allow_html=True
)

if st.button(
    "⚡ ANALYZE INCOMING TRANSACTION",
    use_container_width=True
):

    process_transaction()

    st.rerun()


# ============================================================
# AUTO MODE
# ============================================================

if auto_mode:

    process_transaction()

    time.sleep(
        max(1, 6 - speed)
    )

    st.rerun()


# ============================================================
# LATEST TRANSACTION
# ============================================================

if history:

    latest = history[0]

    transaction = latest["transaction"]

    st.markdown(
        '<div class="section-title">'
        '🎯 ACTIVE THREAT'
        '</div>',
        unsafe_allow_html=True
    )

    # --------------------------------------------------------
    # Transaction details
    # --------------------------------------------------------

    c1, c2, c3, c4 = st.columns(4)

    with c1:

        st.markdown(
            '<div class="hero-card">'
            '<div class="hero-role">TRANSACTION</div>'
            '<div class="hero-name">💳 '
            + transaction["transaction_id"][:10]
            + '</div></div>',
            unsafe_allow_html=True
        )

    with c2:

        st.markdown(
            '<div class="hero-card">'
            '<div class="hero-role">AMOUNT</div>'
            '<div class="hero-name">₹'
            + f"{transaction['amount']:,.2f}"
            + '</div></div>',
            unsafe_allow_html=True
        )

    with c3:

        st.markdown(
            '<div class="hero-card">'
            '<div class="hero-role">LOCATION</div>'
            '<div class="hero-name">🌍 '
            + transaction["location"]
            + '</div></div>',
            unsafe_allow_html=True
        )

    with c4:

        device = (
            "NEW DEVICE"
            if transaction["is_new_device"]
            else "KNOWN DEVICE"
        )

        st.markdown(
            '<div class="hero-card">'
            '<div class="hero-role">DEVICE</div>'
            '<div class="hero-name">📱 '
            + device
            + '</div></div>',
            unsafe_allow_html=True
        )


    # ========================================================
    # RISK SCORE
    # ========================================================

    score = latest["final_score"]

    st.markdown(
        '<div class="section-title">'
        '🧠 NICK FURY — THREAT ASSESSMENT'
        '</div>',
        unsafe_allow_html=True
    )

    if score >= 70:

        risk_class = "high"

    elif score >= 40:

        risk_class = "medium"

    else:

        risk_class = "low"

    st.markdown(
        f'<div class="{risk_class}">'
        f'{score}/100'
        '</div>',
        unsafe_allow_html=True
    )

    st.progress(
        int(score)
    )


    # ========================================================
    # FINAL DECISION
    # ========================================================

    decision = latest["decision"]

    if "BLOCK" in decision:

        st.markdown(
            '<div class="blocked">'
            '🚫 THREAT NEUTRALIZED — TRANSACTION BLOCKED'
            '</div>',
            unsafe_allow_html=True
        )

    elif "VERIFY" in decision:

        st.markdown(
            '<div class="verify">'
            '⚠️ THREAT DETECTED — VERIFICATION REQUIRED'
            '</div>',
            unsafe_allow_html=True
        )

    else:

        st.markdown(
            '<div class="approved">'
            '✅ TRANSACTION CLEARED'
            '</div>',
            unsafe_allow_html=True
        )


    # ========================================================
    # AVENGERS SQUAD
    # ========================================================

    st.markdown(
        '<div class="section-title">'
        '🦸 AVENGERS SQUAD INVESTIGATION'
        '</div>',
        unsafe_allow_html=True
    )

    squad = latest["squad_results"]


    heroes = {

        "Transaction Detective": (
            "⚡",
            "THOR",
            "Transaction Analysis"
        ),

        "Behavior Analyst": (
            "🕷️",
            "SPIDER-MAN",
            "Behavior Analysis"
        ),

        "Device Analyst": (
            "🏹",
            "HAWKEYE",
            "Device Intelligence"
        ),

        "Location Analyst": (
            "🧙",
            "DOCTOR STRANGE",
            "Location Intelligence"
        ),

        "Account Security": (
            "🛡️",
            "CAPTAIN AMERICA",
            "Security Rules"
        )
    }


    cols = st.columns(5)


    for i, (agent, result) in enumerate(
        squad.items()
    ):

        icon, hero, role = heroes.get(
            agent,
            ("🦸", agent, "AI Analyst")
        )

        agent_score = result["score"]

        if agent_score >= 25:

            status = "🔴 HIGH"

        elif agent_score >= 10:

            status = "🟡 MEDIUM"

        else:

            status = "🟢 LOW"


        with cols[i]:

            st.markdown(
                f"""
                <div class="hero-card">

                <div style="
                    font-size:40px;
                    text-align:center;
                ">
                {icon}
                </div>

                <div class="hero-name"
                     style="text-align:center;">
                {hero}
                </div>

                <div class="hero-role"
                     style="text-align:center;">
                {role}
                </div>

                <hr>

                <div style="
                    text-align:center;
                    font-size:25px;
                    font-weight:800;
                ">
                {agent_score}
                </div>

                <div style="
                    text-align:center;
                    color:#94a3b8;
                ">
                RISK POINTS
                </div>

                <br>

                <div style="
                    text-align:center;
                ">
                {status}
                </div>

                </div>
                """,
                unsafe_allow_html=True
            )


    # ========================================================
    # IRON MAN ML
    # ========================================================

    st.markdown(
        '<div class="section-title">'
        '🦾 IRON MAN — AI ANALYSIS'
        '</div>',
        unsafe_allow_html=True
    )

    ml_score = latest["ml_score"]

    ml_col1, ml_col2 = st.columns(2)

    with ml_col1:

        st.metric(
            "🤖 FRAUD PROBABILITY",
            f"{ml_score:.2f}%"
        )

    with ml_col2:

        st.metric(
            "🔧 RULE ENGINE",
            f"{latest['rule_score']}/100"
        )


    # ========================================================
    # EVIDENCE
    # ========================================================

    st.markdown(
        '<div class="section-title">'
        '🔎 EVIDENCE BOARD'
        '</div>',
        unsafe_allow_html=True
    )

    for agent, result in squad.items():

        if result["findings"]:

            st.markdown(
                f"### {agent}"
            )

            for finding in result["findings"]:

                st.write(
                    f"⚠️ {finding}"
                )


# ============================================================
# HISTORY
# ============================================================

st.divider()

st.markdown(
    '<div class="section-title">'
    '📡 MISSION HISTORY'
    '</div>',
    unsafe_allow_html=True
)

if history:

    rows = []

    for item in history:

        transaction = item["transaction"]

        rows.append({

            "Transaction":
                transaction["transaction_id"][:8],

            "User":
                transaction["user_id"],

            "Amount":
                f"₹{transaction['amount']:,.2f}",

            "Location":
                transaction["location"],

            "Risk":
                item["final_score"],

            "Decision":
                item["decision"]

        })

    history_df = pd.DataFrame(rows)

    st.dataframe(
        history_df,
        use_container_width=True,
        hide_index=True
    )

else:

    st.info(
        "No threats detected yet. "
        "Activate the defense system or analyze a transaction."
    )


# ============================================================
# FOOTER
# ============================================================

st.divider()

st.markdown(
    """
    <div style="
        text-align:center;
        color:#64748b;
        padding:20px;
    ">
    🛡️ AVENGERS FRAUD DEFENSE INITIATIVE<br>
    <small>AI • Machine Learning • Real-Time Risk Intelligence</small>
    </div>
    """,
    unsafe_allow_html=True
)
