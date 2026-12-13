import re
from datetime import datetime

import pandas as pd
import plotly.graph_objects as go
import requests
import streamlit as st


# ---------------------------------------------------------
# PAGE CONFIGURATION
# ---------------------------------------------------------

st.set_page_config(
    page_title="WEALTH VISION | Private Wealth Planner",
    page_icon="💎",
    layout="wide",
    initial_sidebar_state="collapsed"
)


# ---------------------------------------------------------
# LUXURY PRIVATE-BANKING THEME & CSS
# ---------------------------------------------------------

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:ital,opsz,wght@0,9..40,400;0,9..40,500;0,9..40,600;0,9..40,700&family=Playfair+Display:wght@500;600;700&display=swap');

:root {
    --burgundy: #5e1931;
    --burgundy-light: #7c2443;
    --gold: #c5a059;
    --gold-soft: #efe6d5;
    --navy: #142136;
    --cream: #f7f4ee;
    --surface: #ffffff;
    --border: #e6dfd3;
    --muted: #6e6862;
}

/* Hide default Streamlit chrome for a pure web-app feel */
#MainMenu {visibility: hidden;}
header[data-testid="stHeader"] {background: transparent;}
footer {visibility: hidden;}

.stApp {
    background-color: var(--cream);
    color: var(--navy);
    font-family: 'DM Sans', sans-serif;
}

.block-container {
    max-width: 1200px;
    padding-top: 1.5rem;
    padding-bottom: 3rem;
}

/* Hero Banner */
.hero {
    background: radial-gradient(circle at 85% 20%, rgba(197, 160, 89, 0.18), transparent 45%),
                linear-gradient(125deg, #3d0f20 0%, #5e1931 55%, #142136 100%);
    padding: 48px 44px;
    border-radius: 20px;
    color: white;
    margin-bottom: 32px;
    border: 1px solid rgba(197, 160, 89, 0.45);
    box-shadow: 0 18px 40px rgba(20, 33, 54, 0.12);
    position: relative;
    overflow: hidden;
}

.hero-badge {
    display: inline-block;
    background: rgba(197, 160, 89, 0.15);
    border: 1px solid rgba(197, 160, 89, 0.45);
    color: #ebd39c;
    padding: 5px 14px;
    border-radius: 999px;
    letter-spacing: 3px;
    font-size: 10px;
    font-weight: 700;
    text-transform: uppercase;
}

.hero-title {
    font-family: 'Playfair Display', serif;
    font-size: clamp(36px, 5.5vw, 58px);
    font-weight: 700;
    margin: 14px 0 6px 0;
    letter-spacing: 1px;
    line-height: 1.1;
}

.hero-subtitle {
    color: #e9dfd3;
    font-size: 16px;
    max-width: 600px;
    line-height: 1.5;
}

/* Section Headers */
.section-eyebrow {
    color: #a6823c;
    letter-spacing: 3px;
    font-size: 10px;
    font-weight: 700;
    text-transform: uppercase;
    margin-bottom: 4px;
}

.section-title {
    font-family: 'Playfair Display', serif;
    color: var(--burgundy);
    font-size: 28px;
    font-weight: 700;
    margin-top: 0;
    margin-bottom: 16px;
}

/* Input Control Wrapper */
.planner-card {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 16px;
    padding: 22px 26px;
    box-shadow: 0 6px 20px rgba(20, 33, 54, 0.03);
    margin-bottom: 10px;
}

div[data-testid="stNumberInput"] {
    width: 100% !important;
}

/* KPI Metric Cards */
.metric-card {
    background: var(--surface);
    border: 1px solid var(--border);
    border-top: 4px solid var(--gold);
    padding: 24px 24px 20px 24px;
    border-radius: 14px;
    min-height: 142px;
    box-shadow: 0 8px 24px rgba(42, 30, 20, 0.04);
    transition: transform 0.2s ease, box-shadow 0.2s ease;
}

.metric-card:hover {
    transform: translateY(-2px);
    box-shadow: 0 12px 28px rgba(42, 30, 20, 0.08);
}

.metric-card.featured {
    background: linear-gradient(180deg, #fffdf9 0%, #ffffff 100%);
    border-top: 4px solid var(--burgundy);
}

.metric-label {
    color: var(--muted);
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 1.4px;
    text-transform: uppercase;
}

.metric-value {
    color: var(--burgundy);
    font-family: 'Playfair Display', serif;
    font-size: clamp(26px, 3vw, 34px);
    font-weight: 700;
    margin: 10px 0 6px 0;
    line-height: 1.15;
}

.metric-sub {
    font-size: 12px;
    color: #5b7a5e;
    font-weight: 600;
}

.metric-sub.neutral {
    color: var(--muted);
    font-weight: 500;
}

/* Tabs Styling */
button[data-baseweb="tab"] {
    font-family: 'DM Sans', sans-serif !important;
    font-weight: 600 !important;
    font-size: 14px !important;
    color: var(--muted) !important;
    padding: 10px 18px !important;
}

button[data-baseweb="tab"][aria-selected="true"] {
    color: var(--burgundy) !important;
}

div[data-baseweb="tab-highlight"] {
    background-color: var(--burgundy) !important;
}

/* Form Container */
div[data-testid="stForm"] {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 16px;
    padding: 28px;
    box-shadow: 0 6px 22px rgba(20, 33, 54, 0.03);
}

/* Buttons */
.stButton button,
.stDownloadButton button,
div[data-testid="stFormSubmitButton"] button {
    background: var(--burgundy);
    color: white;
    border: 1px solid var(--gold);
    border-radius: 10px;
    font-weight: 600;
    letter-spacing: 0.4px;
    padding: 10px 22px;
    transition: all 0.2s ease;
}

.stButton button:hover,
.stDownloadButton button:hover,
div[data-testid="stFormSubmitButton"] button:hover {
    background: var(--burgundy-light);
    color: white;
    border-color: var(--gold);
    box-shadow: 0 4px 12px rgba(94, 25, 49, 0.25);
}

/* Disclaimer Box */
.disclaimer {
    background: #fcf9f2;
    border: 1px solid #e2cfa3;
    border-left: 5px solid var(--gold);
    padding: 22px 24px;
    border-radius: 12px;
    color: #4a4132;
    font-size: 13px;
    line-height: 1.7;
}

/* Footer */
.footer {
    text-align: center;
    color: #7c7267;
    font-size: 11px;
    line-height: 1.9;
    padding: 32px 10px 10px 10px;
    border-top: 1px solid var(--border);
    margin-top: 36px;
    letter-spacing: 0.5px;
}

/* Clean Input Borders */
div[data-testid="stNumberInput"] input,
div[data-testid="stTextInput"] input,
div[data-testid="stTextArea"] textarea {
    border-radius: 8px;
}
</style>
""", unsafe_allow_html=True)


# ---------------------------------------------------------
# HELPER FUNCTIONS
# ---------------------------------------------------------

def format_inr(value):
    """Format a number in Indian currency style (Lakhs & Crores)."""
    value = float(value)
    if abs(value) >= 1_00_00_000:
        return f"₹{value / 1_00_00_000:.2f} Cr"
    elif abs(value) >= 1_00_000:
        return f"₹{value / 1_00_000:.2f} L"
    else:
        return f"₹{value:,.0f}"


def calculate_sip(monthly_sip, annual_return, step_up, years):
    """
    Monthly SIP calculation.
    Contributions are assumed at the beginning of each month.
    The SIP increases once every 12 months.
    """
    monthly_rate = annual_return / 100 / 12
    current_sip = float(monthly_sip)
    portfolio = 0.0
    total_invested = 0.0

    monthly_records = []
    yearly_records = []

    for month in range(1, years * 12 + 1):
        if month > 1 and (month - 1) % 12 == 0:
            current_sip *= (1 + step_up / 100)

        portfolio += current_sip
        total_invested += current_sip
        portfolio *= (1 + monthly_rate)

        monthly_records.append({
            "Month": month,
            "Year_Float": round(month / 12, 2),
            "Investment": total_invested,
            "Portfolio Value": portfolio,
            "Wealth Generated": portfolio - total_invested,
            "Monthly SIP": current_sip
        })

        if month % 12 == 0:
            year_number = month // 12
            yearly_records.append({
                "Year": year_number,
                "Monthly SIP": current_sip,
                "Annual Investment": current_sip * 12,
                "Total Investment": total_invested,
                "Estimated Wealth": portfolio,
                "Wealth Generated": portfolio - total_invested
            })

    return (
        pd.DataFrame(monthly_records),
        pd.DataFrame(yearly_records),
        total_invested,
        portfolio
    )


def save_lead_to_google_sheet(data):
    """Send optional contact and planning details to Google Sheets."""
    try:
        script_url = st.secrets["GOOGLE_SCRIPT_URL"]
        response = requests.post(script_url, json=data, timeout=25)
        response.raise_for_status()

        try:
            result = response.json()
        except ValueError:
            return False, "The Google Apps Script returned an unexpected response."

        if result.get("success"):
            return True, "Your information has been submitted successfully."

        return False, result.get("error", "Google Sheets could not save the submission.")

    except KeyError:
        return False, "GOOGLE_SCRIPT_URL is missing from Streamlit Secrets."
    except requests.exceptions.Timeout:
        return False, "The request timed out. Please try again."
    except requests.exceptions.RequestException as error:
        return False, f"Connection error: {error}"
    except Exception as error:
        return False, f"Unexpected error: {error}"


# ---------------------------------------------------------
# HERO SECTION
# ---------------------------------------------------------

st.markdown("""
<div class="hero">
    <div class="hero-badge">Private Wealth Simulator</div>
    <div class="hero-title">WEALTH VISION</div>
    <div class="hero-subtitle">
        Plan today. Grow tomorrow. Visualize the long-term compounding power of disciplined step-up investments.
    </div>
</div>
""", unsafe_allow_html=True)


# ---------------------------------------------------------
# SIP CALCULATOR INPUTS (RESPONSIVE 2x2 GRID)
# ---------------------------------------------------------

st.markdown("""
<div class="section-eyebrow">STEP 01 · CONFIGURE PARAMETERS</div>
<div class="section-title">Wealth Journey Planner</div>
""", unsafe_allow_html=True)

with st.container(border=True):
    row1_col1, row1_col2 = st.columns(2, gap="large")

    with row1_col1:
        monthly_sip = st.number_input(
            "Initial Monthly SIP (₹)",
            min_value=500,
            max_value=10_00_00_000,
            value=10000,
            step=1000,
            help="Starting monthly investment amount."
        )

    with row1_col2:
        annual_return = st.number_input(
            "Expected Return (% p.a.)",
            min_value=0.0,
            max_value=40.0,
            value=12.0,
            step=0.5,
            help="Expected annualized rate of return."
        )

    row2_col1, row2_col2 = st.columns(2, gap="large")

    with row2_col1:
        step_up = st.number_input(
            "Annual Step-Up (%)",
            min_value=0.0,
            max_value=100.0,
            value=10.0,
            step=1.0,
            help="Percentage increase in your monthly SIP every 12 months."
        )

    with row2_col2:
        years = st.number_input(
            "Duration (Years)",
            min_value=1,
            max_value=50,
            value=15,
            step=1,
            help="Total investment horizon in years."
        )


# ---------------------------------------------------------
# CALCULATIONS
# ---------------------------------------------------------

monthly_df, yearly_df, total_invested, estimated_wealth = calculate_sip(
    monthly_sip,
    annual_return,
    step_up,
    int(years)
)

wealth_generated = estimated_wealth - total_invested
final_monthly_sip = float(yearly_df.iloc[-1]["Monthly SIP"])
wealth_multiplier = (estimated_wealth / total_invested) if total_invested > 0 else 1.0
gain_share = (wealth_generated / estimated_wealth * 100) if estimated_wealth > 0 else 0.0


# ---------------------------------------------------------
# KPI CARDS
# ---------------------------------------------------------

st.markdown("<div style='height: 18px;'></div>", unsafe_allow_html=True)
st.markdown("""
<div class="section-eyebrow">STEP 02 · PROJECTED OUTCOME</div>
<div class="section-title">Your Wealth Snapshot</div>
""", unsafe_allow_html=True)

kpi1, kpi2, kpi3 = st.columns(3, gap="medium")

with kpi1:
    st.markdown(f"""
    <div class="metric-card featured">
        <div class="metric-label">Estimated Corpus</div>
        <div class="metric-value">{format_inr(estimated_wealth)}</div>
        <div class="metric-sub">▲ {wealth_multiplier:.2f}x of total capital invested</div>
    </div>
    """, unsafe_allow_html=True)

with kpi2:
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-label">Total Principal Invested</div>
        <div class="metric-value">{format_inr(total_invested)}</div>
        <div class="metric-sub neutral">Final Monthly SIP: {format_inr(final_monthly_sip)}/mo</div>
    </div>
    """, unsafe_allow_html=True)

with kpi3:
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-label">Net Wealth Generated</div>
        <div class="metric-value">{format_inr(wealth_generated)}</div>
        <div class="metric-sub">+{gain_share:.1f}% of final corpus from returns</div>
    </div>
    """, unsafe_allow_html=True)

st.caption(
    "Illustrative projection based on selected assumptions and monthly compounding. "
    "Actual market returns will vary."
)

st.markdown("<div style='height: 16px;'></div>", unsafe_allow_html=True)


# ---------------------------------------------------------
# ANALYTICS TABS (CHARTS + LEDGER)
# ---------------------------------------------------------

st.markdown("""
<div class="section-eyebrow">STEP 03 · DEEP DIVE</div>
<div class="section-title">Portfolio Analytics & Roadmap</div>
""", unsafe_allow_html=True)

tab_growth, tab_breakdown, tab_ledger = st.tabs([
    "📈 Wealth Growth Trajectory",
    "🍩 Corpus & Step-Up Breakdown",
    "📋 Year-by-Year Roadmap"
])

with tab_growth:
    with st.container(border=True):
        growth_fig = go.Figure()

        growth_fig.add_trace(go.Scatter(
            x=monthly_df["Year_Float"],
            y=monthly_df["Portfolio Value"],
            mode="lines",
            name="Estimated Corpus",
            line=dict(color="#5e1931", width=3.5),
            fill="tozeroy",
            fillcolor="rgba(94, 25, 49, 0.09)",
            hovertemplate="<b>Estimated Corpus:</b> ₹%{y:,.0f}<extra></extra>"
        ))

        growth_fig.add_trace(go.Scatter(
            x=monthly_df["Year_Float"],
            y=monthly_df["Investment"],
            mode="lines",
            name="Total Invested",
            line=dict(color="#c5a059", width=2.5, dash="dash"),
            hovertemplate="<b>Total Invested:</b> ₹%{y:,.0f}<extra></extra>"
        ))

        growth_fig.update_layout(
            height=420,
            template="plotly_white",
            font=dict(family="DM Sans, sans-serif", color="#142136"),
            margin=dict(l=10, r=10, t=30, b=10),
            xaxis_title="Investment Horizon (Years)",
            yaxis_title="Value (₹)",
            legend=dict(
                orientation="h",
                yanchor="bottom",
                y=1.02,
                xanchor="right",
                x=1
            ),
            hovermode="x unified",
            plot_bgcolor="rgba(0,0,0,0)",
            paper_bgcolor="rgba(0,0,0,0)"
        )

        growth_fig.update_xaxes(showgrid=False)
        growth_fig.update_yaxes(tickformat=",.0f", gridcolor="#f0ece3")

        st.plotly_chart(
            growth_fig,
            use_container_width=True,
            config={"displayModeBar": False}
        )

with tab_breakdown:
    with st.container(border=True):
        chart_col1, chart_col2 = st.columns(2, gap="large")

        with chart_col1:
            st.markdown("**Principal vs. Compounding Gains**")
            pie_fig = go.Figure(data=[go.Pie(
                labels=["Total Invested", "Wealth Generated"],
                values=[total_invested, max(wealth_generated, 0)],
                hole=0.68,
                marker=dict(
                    colors=["#c5a059", "#5e1931"],
                    line=dict(color="#ffffff", width=2)
                ),
                textinfo="percent",
                hovertemplate="<b>%{label}</b><br>₹%{value:,.0f} (%{percent})<extra></extra>"
            )])

            pie_fig.update_layout(
                height=340,
                template="plotly_white",
                font=dict(family="DM Sans, sans-serif", color="#142136"),
                showlegend=True,
                legend=dict(orientation="h", y=-0.1, x=0.2),
                margin=dict(l=10, r=10, t=15, b=30),
                annotations=[dict(
                    text=f"<b>{format_inr(estimated_wealth)}</b><br><span style='font-size:11px;color:#6e6862'>Total Corpus</span>",
                    x=0.5, y=0.5, font_size=16, showarrow=False
                )]
            )

            st.plotly_chart(
                pie_fig,
                use_container_width=True,
                config={"displayModeBar": False}
            )

        with chart_col2:
            st.markdown("**Annual Monthly SIP Progression**")
            sip_fig = go.Figure()

            sip_fig.add_trace(go.Bar(
                x=yearly_df["Year"],
                y=yearly_df["Monthly SIP"],
                name="Monthly SIP",
                marker_color="#5e1931",
                marker_line_width=0,
                hovertemplate="<b>Year %{x}</b><br>Monthly SIP: ₹%{y:,.0f}<extra></extra>"
            ))

            sip_fig.update_layout(
                height=340,
                template="plotly_white",
                font=dict(family="DM Sans, sans-serif", color="#142136"),
                xaxis_title="Year",
                yaxis_title="Monthly SIP (₹)",
                margin=dict(l=10, r=10, t=15, b=10),
                plot_bgcolor="rgba(0,0,0,0)",
                paper_bgcolor="rgba(0,0,0,0)"
            )

            sip_fig.update_xaxes(showgrid=False, dtick=1 if years <= 15 else 2)
            sip_fig.update_yaxes(tickformat=",.0f", gridcolor="#f0ece3")

            st.plotly_chart(
                sip_fig,
                use_container_width=True,
                config={"displayModeBar": False}
            )

with tab_ledger:
    with st.container(border=True):
        display_df = yearly_df.copy()

        for column in [
            "Monthly SIP",
            "Annual Investment",
            "Total Investment",
            "Estimated Wealth",
            "Wealth Generated"
        ]:
            display_df[column] = display_df[column].apply(
                lambda value: f"₹{value:,.0f}"
            )

        st.dataframe(
            display_df,
            use_container_width=True,
            hide_index=True,
            height=380
        )

        csv_data = yearly_df.to_csv(index=False).encode("utf-8")

        st.download_button(
            label="⬇ Download Year-wise Projection (CSV)",
            data=csv_data,
            file_name="wealth_vision_projection.csv",
            mime="text/csv"
        )

st.markdown("---")


# ---------------------------------------------------------
# CONTACT AND WEALTH PLANNING INFORMATION FORM
# ---------------------------------------------------------

st.markdown("""
<div class="section-eyebrow">CONNECT WITH US</div>
<div class="section-title">Share Your Wealth Goals</div>
""", unsafe_allow_html=True)

st.write(
    "You can share your details or submit anonymously. "
    "All fields below are optional except the consent confirmation."
)

with st.form("wealth_vision_contact_form"):
    st.markdown("##### 1. Personal Profile *(Optional)*")
    form_col1, form_col2 = st.columns(2, gap="large")

    with form_col1:
        name = st.text_input(
            "Full Name",
            placeholder="Leave blank to submit anonymously"
        )
        email = st.text_input(
            "Email Address",
            placeholder="your@email.com"
        )
        phone = st.text_input(
            "Phone Number",
            placeholder="+91 98765 43210"
        )
        age_range = st.selectbox(
            "Age Bracket",
            [
                "Prefer not to say",
                "Below 25",
                "25–30",
                "31–35",
                "36–40",
                "41–45",
                "46–50",
                "Above 50"
            ]
        )

    with form_col2:
        income_range = st.selectbox(
            "Annual Income Bracket",
            [
                "Prefer not to say",
                "Below ₹5 lakh",
                "₹5–10 lakh",
                "₹10–20 lakh",
                "₹20–30 lakh",
                "₹30–50 lakh",
                "Above ₹50 lakh"
            ]
        )
        monthly_investment = st.text_input(
            "Target Monthly Investment",
            placeholder="e.g., ₹15,000"
        )
        investment_horizon = st.selectbox(
            "Preferred Investment Horizon",
            [
                "Prefer not to say",
                "Below 3 years",
                "3–5 years",
                "5–10 years",
                "10–15 years",
                "15–20 years",
                "Above 20 years"
            ]
        )
        risk_preference = st.selectbox(
            "Risk Appetite",
            [
                "Prefer not to say",
                "Conservative",
                "Moderate",
                "Aggressive",
                "Not sure"
            ]
        )

    st.markdown("<div style='height: 8px;'></div>", unsafe_allow_html=True)
    st.markdown("##### 2. Financial Objectives *(Optional)*")

    investment_goal = st.multiselect(
        "Primary Financial Goals",
        [
            "Retirement Planning",
            "Wealth Creation",
            "Buying a House",
            "Child Education",
            "Child Marriage",
            "Emergency Fund",
            "Travel Planning",
            "Financial Independence",
            "Tax Planning",
            "Other"
        ]
    )

    note_col1, note_col2 = st.columns(2, gap="large")
    with note_col1:
        existing_investments = st.text_area(
            "Existing Portfolio Snapshot",
            placeholder="Mutual funds, equities, FDs, EPF, NPS, etc.",
            height=100
        )
    with note_col2:
        message = st.text_area(
            "Additional Notes or Questions",
            placeholder="Share any specific milestones or questions.",
            height=100
        )

    st.markdown("<div style='height: 6px;'></div>", unsafe_allow_html=True)

    consent = st.checkbox(
        "I understand that the information I submit will be stored "
        "for the purpose described in this form, and I voluntarily agree to submit it."
    )

    submitted = st.form_submit_button(
        "Submit Wealth Profile",
        use_container_width=True
    )

    if submitted:
        if not consent:
            st.warning("Please confirm your consent before submitting.")
        elif email.strip() and not re.match(
            r"^[^@\s]+@[^@\s]+\.[^@\s]+$",
            email.strip()
        ):
            st.error("Please enter a valid email address, or leave it blank.")
        else:
            lead_data = {
                "timestamp": datetime.now().astimezone().isoformat(),
                "name": name.strip(),
                "email": email.strip(),
                "phone": phone.strip(),
                "age_range": age_range,
                "income_range": income_range,
                "monthly_investment": monthly_investment.strip(),
                "investment_horizon": investment_horizon,
                "risk_preference": risk_preference,
                "investment_goal": ", ".join(investment_goal),
                "existing_investments": existing_investments.strip(),
                "message": message.strip(),
                "consent": "Yes"
            }

            with st.spinner("Submitting your information..."):
                success, response_message = save_lead_to_google_sheet(lead_data)

            if success:
                st.success(response_message)
                st.info(
                    "Thank you. You can submit anonymously or share "
                    "only the information you are comfortable providing."
                )
            else:
                st.error(response_message)

st.markdown("<div style='height: 24px;'></div>", unsafe_allow_html=True)


# ---------------------------------------------------------
# SEBI AND INVESTMENT DISCLAIMER
# ---------------------------------------------------------

st.markdown("""
<div class="section-eyebrow">REGULATORY &amp; EDUCATIONAL NOTICE</div>
<div class="section-title">Disclaimer</div>

<div class="disclaimer">
<strong>For educational and informational purposes only.</strong><br><br>
WEALTH VISION is an educational wealth-planning and calculation tool.
The creator of this platform is not registered with the Securities and
Exchange Board of India (SEBI) as an Investment Adviser or Research Analyst.<br><br>
The calculations, projections, examples, and information displayed on this
website are illustrative and based on user-selected assumptions. They do
not represent actual or guaranteed investment returns. Nothing on this website
should be interpreted as personalized investment advice, a recommendation to buy,
sell, or hold any security, or an offer or solicitation to invest in any financial product.<br><br>
Mutual funds, stocks, and other market-linked investments are subject to
market risks. Investors may lose some or all of their invested capital.
Past performance does not guarantee future results. Please evaluate your financial
circumstances and consult a SEBI-registered Investment Adviser before making investment decisions.
</div>
""", unsafe_allow_html=True)


# ---------------------------------------------------------
# FOOTER
# ---------------------------------------------------------

st.markdown("""
<div class="footer">
    <strong>WEALTH VISION</strong> · Plan today. Grow tomorrow. Secure your future.<br>
    DESIGNED &amp; CREATED BY SUBIR DAS<br><br>
    NOT A SEBI-REGISTERED INVESTMENT ADVISER OR RESEARCH ANALYST · EDUCATIONAL TOOL ONLY
</div>
""", unsafe_allow_html=True)
