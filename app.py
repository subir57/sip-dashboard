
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
    page_title="WEALTH VISION | Premium Wealth Planning",
    page_icon="💎",
    layout="wide",
    initial_sidebar_state="collapsed"
)


# ---------------------------------------------------------
# LUXURY THEME
# ---------------------------------------------------------

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Playfair+Display:wght@500;600;700&display=swap');

:root {
    --burgundy: #641d35;
    --gold: #c6a15b;
    --navy: #17243b;
    --cream: #f8f5ef;
    --muted: #77716b;
}

.stApp {
    background: var(--cream);
    color: var(--navy);
    font-family: 'DM Sans', sans-serif;
}

.block-container {
    max-width: 1250px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

.hero {
    background: linear-gradient(120deg, #481326, #702640 60%, #17243b);
    padding: 48px 38px;
    border-radius: 18px;
    color: white;
    margin-bottom: 28px;
    border: 1px solid rgba(198,161,91,.55);
}

.hero-eyebrow {
    color: #e3c98f;
    letter-spacing: 4px;
    font-size: 11px;
    font-weight: 700;
}

.hero-title {
    font-family: 'Playfair Display', serif;
    font-size: clamp(38px, 6vw, 64px);
    font-weight: 700;
    margin: 12px 0 4px 0;
    letter-spacing: 1px;
}

.hero-subtitle {
    color: #f3e8dc;
    font-size: 16px;
}

.section-eyebrow {
    color: var(--gold);
    letter-spacing: 3px;
    font-size: 10px;
    font-weight: 700;
    margin-bottom: 4px;
}

.section-title {
    font-family: 'Playfair Display', serif;
    color: var(--burgundy);
    font-size: 30px;
    margin-top: 0;
    margin-bottom: 15px;
}

.metric-card {
    background: white;
    border: 1px solid #e8dfd1;
    border-top: 3px solid var(--gold);
    padding: 22px;
    border-radius: 12px;
    min-height: 125px;
    box-shadow: 0 5px 18px rgba(42, 30, 20, .04);
}

.metric-label {
    color: #77716b;
    font-size: 12px;
    font-weight: 600;
    letter-spacing: 1px;
    text-transform: uppercase;
}

.metric-value {
    color: var(--burgundy);
    font-family: 'Playfair Display', serif;
    font-size: clamp(23px, 3vw, 32px);
    font-weight: 700;
    margin-top: 12px;
}

.panel {
    background: white;
    border: 1px solid #e8dfd1;
    border-radius: 14px;
    padding: 22px;
    margin-top: 12px;
    margin-bottom: 18px;
}

div[data-testid="stForm"] {
    background: white;
    border: 1px solid #e8dfd1;
    border-radius: 14px;
    padding: 22px;
}

.stButton button,
.stDownloadButton button,
div[data-testid="stFormSubmitButton"] button {
    background: var(--burgundy);
    color: white;
    border: 1px solid var(--gold);
    border-radius: 8px;
    font-weight: 600;
    padding: 10px 20px;
}

.stButton button:hover,
.stDownloadButton button:hover,
div[data-testid="stFormSubmitButton"] button:hover {
    background: #842b49;
    color: white;
    border-color: var(--gold);
}

.disclaimer {
    background: #fffaf0;
    border: 1px solid #dfc994;
    border-left: 5px solid var(--gold);
    padding: 18px;
    border-radius: 9px;
    color: #514735;
    font-size: 13px;
    line-height: 1.65;
}

.footer {
    text-align: center;
    color: #81776c;
    font-size: 11px;
    line-height: 1.8;
    padding: 28px 10px 8px 10px;
    border-top: 1px solid #e5dccf;
    margin-top: 30px;
}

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
    """Format a number in Indian currency style."""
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

        # Increase SIP at the start of each new investment year
        if month > 1 and (month - 1) % 12 == 0:
            current_sip *= (1 + step_up / 100)

        # Beginning-of-month contribution
        portfolio += current_sip
        total_invested += current_sip

        # Monthly compounding
        portfolio *= (1 + monthly_rate)

        monthly_records.append({
            "Month": month,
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

        response = requests.post(
            script_url,
            json=data,
            timeout=25
        )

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
    <div class="hero-eyebrow">PREMIUM WEALTH MANAGEMENT</div>
    <div class="hero-title">WEALTH VISION</div>
    <div class="hero-subtitle">
        Plan today. Grow tomorrow. Secure your future.
    </div>
</div>
""", unsafe_allow_html=True)


# ---------------------------------------------------------
# SIP CALCULATOR INPUTS
# ---------------------------------------------------------

st.markdown("""
<div class="section-eyebrow">YOUR FINANCIAL JOURNEY</div>
<div class="section-title">Wealth Journey Planner</div>
""", unsafe_allow_html=True)

input_col1, input_col2, input_col3, input_col4 = st.columns(4)

with input_col1:
    monthly_sip = st.number_input(
        "Initial Monthly SIP (₹)",
        min_value=500,
        max_value=10_00_00_000,
        value=10000,
        step=1000
    )

with input_col2:
    annual_return = st.number_input(
        "Expected Annual Return (%)",
        min_value=0.0,
        max_value=40.0,
        value=12.0,
        step=0.5
    )

with input_col3:
    step_up = st.number_input(
        "Annual SIP Step-Up (%)",
        min_value=0.0,
        max_value=100.0,
        value=10.0,
        step=1.0
    )

with input_col4:
    years = st.number_input(
        "Investment Duration (Years)",
        min_value=1,
        max_value=50,
        value=15,
        step=1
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


# ---------------------------------------------------------
# KPI CARDS
# ---------------------------------------------------------

st.markdown("### Your Wealth Snapshot")

kpi1, kpi2, kpi3 = st.columns(3)

with kpi1:
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-label">Estimated Wealth</div>
        <div class="metric-value">{format_inr(estimated_wealth)}</div>
    </div>
    """, unsafe_allow_html=True)

with kpi2:
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-label">Total Invested</div>
        <div class="metric-value">{format_inr(total_invested)}</div>
    </div>
    """, unsafe_allow_html=True)

with kpi3:
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-label">Wealth Generated</div>
        <div class="metric-value">{format_inr(wealth_generated)}</div>
    </div>
    """, unsafe_allow_html=True)

st.caption(
    "Illustrative calculation based on the assumptions selected above. "
    "Actual investment returns may be higher or lower."
)

st.markdown("---")


# ---------------------------------------------------------
# GROWTH CHART
# ---------------------------------------------------------

st.markdown("""
<div class="section-eyebrow">LONG-TERM PROJECTION</div>
<div class="section-title">Your Wealth Growth</div>
""", unsafe_allow_html=True)

growth_fig = go.Figure()

growth_fig.add_trace(go.Scatter(
    x=monthly_df["Month"] / 12,
    y=monthly_df["Portfolio Value"],
    mode="lines",
    name="Estimated Wealth",
    line=dict(color="#641d35", width=3),
    fill="tozeroy",
    fillcolor="rgba(100,29,53,0.08)"
))

growth_fig.add_trace(go.Scatter(
    x=monthly_df["Month"] / 12,
    y=monthly_df["Investment"],
    mode="lines",
    name="Total Invested",
    line=dict(color="#c6a15b", width=2, dash="dash")
))

growth_fig.update_layout(
    height=420,
    template="plotly_white",
    margin=dict(l=15, r=15, t=25, b=15),
    xaxis_title="Investment Year",
    yaxis_title="Amount (₹)",
    legend=dict(orientation="h", y=1.12),
    hovermode="x unified"
)

growth_fig.update_yaxes(tickformat=",.0f")

st.plotly_chart(growth_fig, use_container_width=True)


# ---------------------------------------------------------
# INVESTMENT VS WEALTH GENERATED
# ---------------------------------------------------------

st.markdown("""
<div class="section-eyebrow">PORTFOLIO COMPOSITION</div>
<div class="section-title">Investment vs Wealth Generated</div>
""", unsafe_allow_html=True)

chart_col1, chart_col2 = st.columns(2)

with chart_col1:
    pie_fig = go.Figure(data=[go.Pie(
        labels=["Total Invested", "Wealth Generated"],
        values=[total_invested, max(wealth_generated, 0)],
        hole=0.65,
        marker=dict(colors=["#c6a15b", "#641d35"]),
        textinfo="label+percent"
    )])

    pie_fig.update_layout(
        height=350,
        template="plotly_white",
        showlegend=True,
        margin=dict(l=10, r=10, t=20, b=10)
    )

    st.plotly_chart(pie_fig, use_container_width=True)

with chart_col2:
    sip_fig = go.Figure()

    sip_fig.add_trace(go.Bar(
        x=yearly_df["Year"],
        y=yearly_df["Monthly SIP"],
        name="Monthly SIP",
        marker_color="#641d35"
    ))

    sip_fig.update_layout(
        height=350,
        template="plotly_white",
        xaxis_title="Investment Year",
        yaxis_title="Monthly SIP (₹)",
        margin=dict(l=10, r=10, t=20, b=10)
    )

    st.plotly_chart(sip_fig, use_container_width=True)


# ---------------------------------------------------------
# YEAR-WISE PROJECTION TABLE
# ---------------------------------------------------------

st.markdown("""
<div class="section-eyebrow">YEAR-BY-YEAR BREAKDOWN</div>
<div class="section-title">Your Investment Roadmap</div>
""", unsafe_allow_html=True)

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
    hide_index=True
)

csv_data = yearly_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download Year-wise Projection (CSV)",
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
    "All fields below are optional except the consent confirmation. "
    "Leave any field blank if you do not wish to share that information."
)

with st.form("wealth_vision_contact_form"):

    st.markdown("#### Personal Information")

    form_col1, form_col2 = st.columns(2)

    with form_col1:
        name = st.text_input(
            "Name (Optional)",
            placeholder="Leave blank to submit anonymously"
        )

        email = st.text_input(
            "Email Address (Optional)",
            placeholder="your@email.com"
        )

        phone = st.text_input(
            "Phone Number (Optional)",
            placeholder="Your contact number"
        )

        age_range = st.selectbox(
            "Age Range (Optional)",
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
            "Annual Income Range (Optional)",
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
            "Potential Monthly Investment (Optional)",
            placeholder="e.g. ₹10,000"
        )

        investment_horizon = st.selectbox(
            "Investment Horizon (Optional)",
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
            "Risk Preference (Optional)",
            [
                "Prefer not to say",
                "Conservative",
                "Moderate",
                "Aggressive",
                "Not sure"
            ]
        )

    st.markdown("#### Financial Goals")

    investment_goal = st.multiselect(
        "What are your financial goals? (Optional)",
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

    existing_investments = st.text_area(
        "Existing Investments (Optional)",
        placeholder=(
            "You may share details of mutual funds, stocks, "
            "FDs, EPF, NPS or other investments."
        )
    )

    message = st.text_area(
        "Anything else you would like to share? (Optional)",
        placeholder="Share your goals, questions or other information."
    )

    consent = st.checkbox(
        "I understand that the information I submit will be stored "
        "for the purpose described in this form. I voluntarily agree "
        "to submit it."
    )

    submitted = st.form_submit_button(
        "Submit Information",
        use_container_width=True
    )

    if submitted:

        if not consent:
            st.warning(
                "Please confirm your consent before submitting."
            )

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
                success, response_message = save_lead_to_google_sheet(
                    lead_data
                )

            if success:
                st.success(response_message)
                st.info(
                    "Thank you. You can submit anonymously or share "
                    "only the information you are comfortable providing."
                )
            else:
                st.error(response_message)


# ---------------------------------------------------------
# SEBI AND INVESTMENT DISCLAIMER
# ---------------------------------------------------------

st.markdown("""
<div class="section-eyebrow">IMPORTANT INFORMATION</div>
<div class="section-title">Disclaimer</div>

<div class="disclaimer">
<strong>Educational and informational purpose only.</strong><br><br>

WEALTH VISION is an educational wealth-planning and calculation tool.
The creator of this platform is not registered with the Securities and
Exchange Board of India (SEBI) as an Investment Adviser or Research Analyst.

The calculations, projections, examples and information displayed on this
website are illustrative and based on user-selected assumptions. They do
not represent actual or guaranteed investment returns.

Nothing on this website should be interpreted as personalized investment
advice, a recommendation to buy, sell or hold any security, or an offer
or solicitation to invest in any financial product.

Mutual funds, stocks and other market-linked investments are subject to
market risks. Investors may lose some or all of their invested capital.
Past performance does not guarantee future results.

Please evaluate your financial circumstances and consult a SEBI-registered
Investment Adviser before making investment decisions.
</div>
""", unsafe_allow_html=True)


# ---------------------------------------------------------
# FOOTER
# ---------------------------------------------------------

st.markdown("""
<div class="footer">
    <strong>WEALTH VISION</strong><br>
    Plan today. Grow tomorrow. Secure your future.<br><br>

    DESIGNED &amp; CREATED BY SUBIR DAS<br><br>

    NOT A SEBI-REGISTERED INVESTMENT ADVISER OR RESEARCH ANALYST<br>
    Educational tool only. Investment returns are not guaranteed.
</div>
""", unsafe_allow_html=True)
