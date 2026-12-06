
import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import requests
import re
from datetime import datetime

# ==========================================================
# PAGE CONFIGURATION
# ==========================================================

st.set_page_config(
    page_title="Wealth Vision | SIP Planner",
    page_icon="💎",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ==========================================================
# LUXURY THEME
# ==========================================================

st.markdown("""
<style>
    .stApp {
        background: linear-gradient(135deg, #100F1B, #211827);
        color: #F5E5C5;
    }

    h1, h2, h3 {
        color: #F5E5C5 !important;
        font-family: Georgia, serif !important;
    }

    p, label, span {
        color: #E6D7C6;
    }

    div[data-testid="stMetric"] {
        background: linear-gradient(135deg, #302333, #482B40);
        border: 1px solid #8B6B51;
        padding: 20px;
        border-radius: 14px;
    }

    div[data-testid="stMetricLabel"] {
        color: #D9B978 !important;
    }

    div[data-testid="stMetricValue"] {
        color: #F5E5C5 !important;
    }

    div[data-testid="stForm"] {
        background: #241D2B;
        border: 1px solid #8B6B51;
        border-radius: 15px;
        padding: 20px;
    }

    .stButton button,
    .stDownloadButton button,
    .stFormSubmitButton button {
        background: #762D49;
        color: white;
        border: 1px solid #D9B978;
        border-radius: 9px;
    }

    .stButton button:hover,
    .stDownloadButton button:hover,
    .stFormSubmitButton button:hover {
        background: #923B5B;
        color: white;
        border: 1px solid #F5E5C5;
    }

    hr {
        border-color: #80634D;
    }

    .brand-caption {
        color: #D9B978;
        letter-spacing: 3px;
        font-size: 11px;
        font-weight: bold;
    }

    .gold-text {
        color: #D9B978;
    }
</style>
""", unsafe_allow_html=True)

# ==========================================================
# HELPER FUNCTIONS
# ==========================================================

def format_inr(value):
    value = float(value)

    if value >= 10000000:
        return f"₹{value / 10000000:.2f} Cr"
    elif value >= 100000:
        return f"₹{value / 100000:.2f} L"
    else:
        return f"₹{value:,.0f}"


def calculate_sip(monthly_sip, annual_return, step_up, years):
    monthly_rate = annual_return / 100 / 12
    step_rate = step_up / 100

    portfolio = 0.0
    total_invested = 0.0
    records = []

    for year in range(1, years + 1):

        current_sip = monthly_sip * ((1 + step_rate) ** (year - 1))
        annual_investment = current_sip * 12

        for month in range(1, 13):
            # Contribution at beginning of each month
            portfolio = (portfolio + current_sip) * (1 + monthly_rate)
            total_invested += current_sip

        gains = portfolio - total_invested

        records.append({
            "Year": year,
            "Monthly SIP": current_sip,
            "Annual Investment": annual_investment,
            "Total Invested": total_invested,
            "Portfolio Value": portfolio,
            "Wealth Generated": gains
        })

    return pd.DataFrame(records)


# ==========================================================
# MAIN LUXURY HEADER
# ==========================================================

st.markdown(
    '<p class="brand-caption">PREMIUM WEALTH MANAGEMENT</p>',
    unsafe_allow_html=True
)

st.title("WEALTH VISION")

st.markdown(
    "Plan today. Grow tomorrow. Secure your future."
)

st.caption("DESIGNED & CREATED BY SUBIR DAS")

st.divider()

# ==========================================================
# SIP CALCULATOR INPUTS
# ==========================================================

st.header("Your Investment Strategy")

st.write(
    "Adjust your investment assumptions to explore your "
    "potential long-term wealth."
)

input_col1, input_col2 = st.columns(2)

with input_col1:
    monthly_sip = st.number_input(
        "Starting Monthly SIP (₹)",
        min_value=500,
        max_value=10000000,
        value=10000,
        step=500
    )

    annual_return = st.slider(
        "Expected Annual Return (%)",
        min_value=0.0,
        max_value=30.0,
        value=12.0,
        step=0.5
    )

with input_col2:
    step_up = st.slider(
        "Annual SIP Step-Up (%)",
        min_value=0,
        max_value=30,
        value=10,
        step=1
    )

    years = st.slider(
        "Investment Duration (Years)",
        min_value=1,
        max_value=40,
        value=15,
        step=1
    )

# ==========================================================
# CALCULATIONS
# ==========================================================

df = calculate_sip(
    monthly_sip,
    annual_return,
    step_up,
    years
)

total_portfolio = float(df["Portfolio Value"].iloc[-1])
total_invested = float(df["Total Invested"].iloc[-1])
total_gains = total_portfolio - total_invested

# ==========================================================
# KPI CARDS
# ==========================================================

st.divider()

st.caption("YOUR WEALTH AT A GLANCE")

kpi1, kpi2, kpi3 = st.columns(3)

with kpi1:
    st.metric(
        f"ESTIMATED WEALTH ({years} YEARS)",
        format_inr(total_portfolio)
    )
    st.caption("Projected portfolio value")

with kpi2:
    st.metric(
        "TOTAL INVESTED",
        format_inr(total_invested)
    )
    st.caption("Your cumulative contributions")

with kpi3:
    st.metric(
        "WEALTH GENERATED",
        format_inr(total_gains)
    )
    st.caption("Estimated investment gains")

# ==========================================================
# WEALTH JOURNEY
# ==========================================================

st.divider()

st.caption("YOUR FINANCIAL JOURNEY")
st.header("The Wealth Journey")

st.write(
    "Watch your investments compound and your financial "
    "future take shape."
)

# ==========================================================
# PORTFOLIO GROWTH CHART
# ==========================================================

growth_fig = go.Figure()

growth_fig.add_trace(go.Scatter(
    x=df["Year"],
    y=df["Portfolio Value"],
    mode="lines+markers",
    name="Portfolio Value",
    line=dict(color="#D9B978", width=3),
    fill="tozeroy",
    fillcolor="rgba(217,185,120,0.10)"
))

growth_fig.add_trace(go.Scatter(
    x=df["Year"],
    y=df["Total Invested"],
    mode="lines+markers",
    name="Total Invested",
    line=dict(color="#A96A83", width=2, dash="dash")
))

growth_fig.update_layout(
    title="Projected Portfolio Growth",
    xaxis_title="Investment Year",
    yaxis_title="Portfolio Value (₹)",
    template="plotly_dark",
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    hovermode="x unified",
    legend=dict(orientation="h", y=1.12),
    margin=dict(l=10, r=10, t=65, b=10)
)

st.plotly_chart(
    growth_fig,
    use_container_width=True
)

# ==========================================================
# INVESTED VS WEALTH GENERATED
# ==========================================================

st.divider()

chart_col1, chart_col2 = st.columns(2)

with chart_col1:

    pie_fig = go.Figure(data=[go.Pie(
        labels=["Total Invested", "Wealth Generated"],
        values=[total_invested, max(total_gains, 0)],
        hole=0.65,
        marker=dict(
            colors=["#A96A83", "#D9B978"],
            line=dict(color="#211827", width=2)
        ),
        textinfo="label+percent"
    )])

    pie_fig.update_layout(
        title="Invested vs Wealth Generated",
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        showlegend=False,
        margin=dict(l=10, r=10, t=65, b=10)
    )

    st.plotly_chart(
        pie_fig,
        use_container_width=True
    )

with chart_col2:

    sip_fig = go.Figure()

    sip_fig.add_trace(go.Bar(
        x=df["Year"],
        y=df["Annual Investment"],
        name="Annual SIP",
        marker_color="#D9B978"
    ))

    sip_fig.update_layout(
        title="Annual SIP Contribution",
        xaxis_title="Year",
        yaxis_title="Annual Investment (₹)",
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        margin=dict(l=10, r=10, t=65, b=10)
    )

    st.plotly_chart(
        sip_fig,
        use_container_width=True
    )

# ==========================================================
# YEAR-WISE INVESTMENT TABLE
# ==========================================================

st.divider()

st.header("Year-Wise Wealth Projection")

display_df = df.copy()

display_df["Monthly SIP"] = display_df["Monthly SIP"].apply(
    lambda x: f"₹{x:,.0f}"
)

display_df["Annual Investment"] = display_df["Annual Investment"].apply(
    lambda x: f"₹{x:,.0f}"
)

for column in [
    "Total Invested",
    "Portfolio Value",
    "Wealth Generated"
]:
    display_df[column] = display_df[column].apply(
        lambda x: f"₹{x:,.0f}"
    )

st.dataframe(
    display_df,
    use_container_width=True,
    hide_index=True
)

# ==========================================================
# CSV DOWNLOAD
# ==========================================================

csv_df = df.copy()

csv = csv_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="DOWNLOAD WEALTH PROJECTION (CSV)",
    data=csv,
    file_name="wealth_vision_sip_projection.csv",
    mime="text/csv",
    use_container_width=True
)

# ==========================================================
# GOOGLE SHEETS CONNECTION
# ==========================================================

def save_lead_to_google_sheet(data):

    try:
        url = st.secrets["GOOGLE_SCRIPT_URL"]

        response = requests.post(
            url,
            json=data,
            timeout=40,
            allow_redirects=True
        )

        response.raise_for_status()

        try:
            result = response.json()
        except ValueError:
            return False, (
                "Google returned a non-JSON response. "
                "Check Apps Script deployment permissions."
            )

        if result.get("success"):
            return True, "Saved successfully"

        return False, result.get(
            "error",
            "Google Apps Script rejected the submission."
        )

    except requests.exceptions.Timeout:
        return False, "Google Apps Script timed out."

    except requests.exceptions.RequestException as error:
        return False, f"Network error: {str(error)}"

    except Exception as error:
        return False, f"Configuration or connection error: {str(error)}"


# ==========================================================
# CONTACT FORM
# ==========================================================

st.divider()

st.caption("LET'S CONNECT")

st.header("Let's Plan Your Financial Future")

st.write(
    "Have questions about your investment goals? "
    "Share your details and send us an enquiry."
)

with st.container(border=True):

    with st.form(
        "google_sheets_contact_form",
        clear_on_submit=True
    ):

        col1, col2 = st.columns(2)

        with col1:
            lead_name = st.text_input(
                "Full Name *",
                placeholder="Enter your full name"
            )

        with col2:
            lead_email = st.text_input(
                "Email Address *",
                placeholder="Enter your email address"
            )

        col3, col4 = st.columns(2)

        with col3:
            lead_phone = st.text_input(
                "Mobile Number",
                placeholder="Enter mobile number"
            )

        with col4:
            lead_goal = st.selectbox(
                "Investment Goal",
                [
                    "Retirement Planning",
                    "Wealth Creation",
                    "Financial Independence (FIRE)",
                    "Child Education",
                    "Buying a House",
                    "Other"
                ]
            )

        lead_message = st.text_area(
            "Your Message",
            placeholder="Tell us about your financial goals..."
        )

        lead_consent = st.checkbox(
            "I agree to be contacted regarding my enquiry."
        )

        submitted = st.form_submit_button(
            "SUBMIT ENQUIRY",
            use_container_width=True
        )

        if submitted:

            if not lead_name.strip():
                st.error("Please enter your name.")

            elif not re.fullmatch(
                r"[^@\s]+@[^@\s]+\.[^@\s]+",
                lead_email.strip()
            ):
                st.error("Please enter a valid email address.")

            elif not lead_consent:
                st.warning("Please provide consent.")

            else:

                lead_data = {
                    "name": lead_name.strip(),
                    "email": lead_email.strip(),
                    "phone": lead_phone.strip(),
                    "goal": lead_goal,
                    "message": lead_message.strip(),
                    "consent": True
                }

                with st.spinner("Submitting your enquiry..."):

                    success, error_message = (
                        save_lead_to_google_sheet(lead_data)
                    )

                if success:
                    st.success(
                        "Thank you! Your enquiry was submitted successfully."
                    )
                else:
                    st.error(
                        f"Submission failed: {error_message}"
                    )

# ==========================================================
# FOOTER
# ==========================================================

st.divider()

st.markdown(
    '<p class="brand-caption" style="text-align:center;">'
    'WEALTH VISION</p>',
    unsafe_allow_html=True
)

st.markdown(
    "<p style='text-align:center;'>"
    "Created with passion by Subir Das"
    "</p>",
    unsafe_allow_html=True
)

st.caption(
    "Illustrative projections only. Actual market returns "
    "are not guaranteed. This calculator is for educational "
    "purposes and does not constitute investment advice."
)
