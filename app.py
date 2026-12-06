import streamlit as st
import pandas as pd
import plotly.graph_objects as go

st.set_page_config(
    page_title="Wealth Vision | Subir Das",
    page_icon="💎",
    layout="wide"
)

# PREMIUM LUXURY DESIGN
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&display=swap');

.stApp {
    background: linear-gradient(135deg,#F7F3EC,#EEE6DB);
    color: #292438;
    font-family: 'DM Sans',sans-serif;
}

[data-testid="stSidebar"] {
    background: linear-gradient(180deg,#171727,#43243C);
}

[data-testid="stSidebar"] * {
    color: #F8EEDC !important;
}

.kpi-card {
    background: linear-gradient(145deg,#FFFFFF,#F5EEE4);
    border: 1px solid #D9B978;
    border-radius: 18px;
    padding: 23px;
    min-height: 125px;
    box-shadow: 0 7px 22px rgba(42,29,42,.09);
}

.kpi-primary {
    background: linear-gradient(135deg,#55243F,#8B3B56);
    color: white;
    border: 1px solid #D9B978;
    border-radius: 18px;
    padding: 23px;
    min-height: 125px;
}

.kpi-label {
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 1px;
    opacity: .85;
}

.kpi-value {
    font-size: 27px;
    font-weight: 800;
    margin-top: 9px;
}

.kpi-sub {
    font-size: 12px;
    margin-top: 7px;
    opacity: .75;
}

.stButton>button,
.stDownloadButton>button {
    background: linear-gradient(100deg,#762D49,#B17B53);
    color: white;
    border: 1px solid #D9B978;
    border-radius: 12px;
    font-weight: 700;
}

[data-testid="stDataFrame"] {
    border: 1px solid #D9B978;
    border-radius: 12px;
}

hr {
    border-color: #D9B978;
}

footer {
    visibility: hidden;
}
</style>
""", unsafe_allow_html=True)


def format_inr(amount):
    return f"₹{amount:,.0f}"


@st.cache_data(show_spinner=False)
def calculate_step_up_sip(initial_sip, annual_return_pct,
                          step_up_pct, years):

    monthly_factor = (1 + annual_return_pct / 100) ** (1 / 12)
    step_up_factor = 1 + step_up_pct / 100

    portfolio = 0.0
    current_sip = float(initial_sip)
    invested = 0.0
    rows = []

    for month in range(1, years * 12 + 1):

        if month > 1 and (month - 1) % 12 == 0:
            current_sip *= step_up_factor

        invested += current_sip
        portfolio = (portfolio + current_sip) * monthly_factor

        if month % 12 == 0:
            rows.append({
                "Year": month // 12,
                "Monthly SIP": round(current_sip),
                "Annual Contribution": round(current_sip * 12),
                "Total Invested": round(invested),
                "Estimated Return": round(portfolio - invested),
                "Portfolio Value": round(portfolio),
            })

    return pd.DataFrame(rows)


# SIDEBAR INPUTS
with st.sidebar:
    st.markdown("## 💎 Wealth Planner")
    st.caption("PERSONAL INVESTMENT SIMULATOR")

    initial_sip = st.number_input(
        "Initial Monthly SIP (₹)",
        min_value=500,
        max_value=500000,
        value=10000,
        step=500
    )

    expected_return = st.slider(
        "Expected Annual Return (%)",
        1.0, 30.0, 12.0, 0.5
    )

    step_up_rate = st.slider(
        "Annual Step-Up (%)",
        0.0, 30.0, 10.0, 1.0
    )

    years = st.slider(
        "Investment Duration (Years)",
        1, 50, 15
    )

    st.divider()
    st.caption("Designed & Created by Subir Das")


# CALCULATIONS
df = calculate_step_up_sip(
    initial_sip,
    expected_return,
    step_up_rate,
    years
)

final = df.iloc[-1]

total_portfolio = final["Portfolio Value"]
total_invested = final["Total Invested"]
total_gains = final["Estimated Return"]


# MAIN LUXURY HEADER
with st.container(border=True):
    st.caption("PREMIUM WEALTH MANAGEMENT")
    st.title("WEALTH VISION")
    st.write("Plan today. Grow tomorrow. Secure your future.")
    st.divider()
    st.caption("DESIGNED & CREATED BY SUBIR DAS")


# KPI CARDS
col1, col2, col3 = st.columns(3)

with col1:
    st.markdown(f"""
    <div class="kpi-primary">
        <div class="kpi-label">ESTIMATED WEALTH ({years} YEARS)</div>
        <div class="kpi-value">{format_inr(total_portfolio)}</div>
        <div class="kpi-sub">Projected portfolio value</div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-label">TOTAL INVESTED</div>
        <div class="kpi-value">{format_inr(total_invested)}</div>
        <div class="kpi-sub">Your cumulative contributions</div>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-label">WEALTH GENERATED</div>
        <div class="kpi-value" style="color:#9B485C;">
            {format_inr(total_gains)}
        </div>
        <div class="kpi-sub">Estimated investment gains</div>
    </div>
    """, unsafe_allow_html=True)


# WEALTH JOURNEY SECTION
with st.container(border=True):
    st.caption("YOUR FINANCIAL JOURNEY")
    st.header("The Wealth Journey")
    st.write(
        "Watch your investments compound and your financial "
        "future take shape."
    )


# GROWTH CHART
fig = go.Figure()

fig.add_trace(go.Scatter(
    x=df["Year"],
    y=df["Portfolio Value"],
    mode="lines+markers",
    name="Portfolio Value",
    fill="tozeroy",
    line=dict(color="#893448", width=4),
    fillcolor="rgba(137,52,72,0.13)"
))

fig.add_trace(go.Scatter(
    x=df["Year"],
    y=df["Total Invested"],
    mode="lines+markers",
    name="Total Invested",
    line=dict(color="#D9B978", width=3, dash="dash")
))

fig.update_layout(
    title="Wealth Accumulation Over Time",
    xaxis_title="Investment Year",
    yaxis_title="Portfolio Value (₹)",
    template="plotly_white",
    height=420,
    hovermode="x unified",
    legend=dict(orientation="h", y=1.12),
    margin=dict(l=20,r=20,t=70,b=30)
)

st.plotly_chart(
    fig,
    use_container_width=True,
    config={"displayModeBar": False}
)


# INVESTMENT BREAKDOWN
st.markdown("""
<div style="color:#762D49;font-family:Georgia,serif;
            font-size:27px;font-weight:700;margin:25px 0 12px;">
    Investment Insights
</div>
""", unsafe_allow_html=True)

left, right = st.columns(2)

with left:
    fig_pie = go.Figure(data=[go.Pie(
        labels=["Invested Capital", "Estimated Gains"],
        values=[total_invested, max(0,total_gains)],
        hole=0.62,
        marker=dict(colors=["#762D49","#D9B978"]),
        textinfo="label+percent"
    )])

    fig_pie.update_layout(
        title="Capital vs Wealth Generated",
        template="plotly_white",
        height=350
    )

    st.plotly_chart(
        fig_pie,
        use_container_width=True,
        config={"displayModeBar": False}
    )

with right:
    fig_bar = go.Figure(data=[go.Bar(
        x=df["Year"],
        y=df["Monthly SIP"],
        marker=dict(
            color=df["Monthly SIP"],
            colorscale=["#D9B978","#762D49"]
        )
    )])

    fig_bar.update_layout(
        title="Annual Monthly SIP Progression",
        xaxis_title="Year",
        yaxis_title="Monthly SIP (₹)",
        template="plotly_white",
        height=350
    )

    st.plotly_chart(
        fig_bar,
        use_container_width=True,
        config={"displayModeBar": False}
    )


# YEAR-WISE STATEMENT
st.markdown("""
<div style="color:#762D49;font-family:Georgia,serif;
            font-size:27px;font-weight:700;margin:25px 0 12px;">
    Wealth Growth Statement
</div>
""", unsafe_allow_html=True)

display = df.copy()

for col in [
    "Monthly SIP",
    "Annual Contribution",
    "Total Invested",
    "Estimated Return",
    "Portfolio Value"
]:
    display[col] = display[col].apply(format_inr)

st.dataframe(
    display,
    use_container_width=True,
    hide_index=True
)


# DOWNLOAD REPORT
st.download_button(
    "⬇ Download Investment Report",
    data=df.to_csv(index=False).encode("utf-8"),
    file_name="Subir_Das_SIP_Investment_Report.csv",
    mime="text/csv"
)


# FOOTER
st.markdown("""
<div style="
    background:#211B2B;
    border:1px solid #D9B978;
    border-radius:14px;
    padding:20px;
    margin-top:30px;
    text-align:center;
">
    <div style="color:#D9B978;font-size:12px;
                letter-spacing:2px;font-weight:700;">
        WEALTH VISION
    </div>
    <div style="color:#F5E5C5;font-size:13px;margin-top:8px;">
        Created with passion by Subir Das
    </div>
    <div style="color:#BDB5AC;font-size:10px;margin-top:8px;">
        Illustrative projections only. Actual market returns
        are not guaranteed.
    </div>
</div>
""", unsafe_allow_html=True)
