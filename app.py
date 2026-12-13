import math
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

#MainMenu {visibility: hidden;}
header[data-testid="stHeader"] {background: transparent;}
footer {visibility: hidden;}

/* Enforce consistent light-luxury surface even when OS/browser is in Dark Mode */
.stApp,
[data-testid="stAppViewContainer"],
[data-testid="stMain"] {
    background-color: var(--cream) !important;
    color: var(--navy) !important;
    font-family: 'DM Sans', sans-serif;
}

.block-container {
    max-width: 1200px;
    padding-top: 1.5rem;
    padding-bottom: 3rem;
}

/* Force readable text across markdown, captions, radios, and checkboxes */
.stApp p,
.stApp span,
.stApp li,
.stApp label,
div[data-testid="stMarkdownContainer"] p,
div[data-testid="stCaptionContainer"] p,
div[data-testid="stCheckbox"] label p,
div[data-testid="stRadio"] label p {
    color: #142136 !important;
}

div[data-testid="stCaptionContainer"] p {
    color: #5f5852 !important;
    font-size: 13px !important;
}

/* Force all widget labels & inputs to remain visible with crisp contrast */
div[data-testid="stNumberInput"] label,
div[data-testid="stNumberInput"] label p,
div[data-testid="stTextInput"] label,
div[data-testid="stTextInput"] label p,
div[data-testid="stSelectbox"] label,
div[data-testid="stSelectbox"] label p,
div[data-testid="stMultiSelect"] label,
div[data-testid="stMultiSelect"] label p,
div[data-testid="stTextArea"] label,
div[data-testid="stTextArea"] label p,
div[data-testid="stRadio"] > label,
div[data-testid="stRadio"] > label p {
    color: #142136 !important;
    font-weight: 600 !important;
    font-size: 14px !important;
    opacity: 1 !important;
    visibility: visible !important;
}

div[data-testid="stNumberInput"],
div[data-testid="stNumberInput"] > div {
    width: 100% !important;
    visibility: visible !important;
    opacity: 1 !important;
}

div[data-testid="stNumberInput"] input,
div[data-testid="stTextInput"] input,
div[data-testid="stTextArea"] textarea,
div[data-baseweb="select"] > div,
div[data-baseweb="input"] > div {
    background-color: #ffffff !important;
    color: #142136 !important;
    border-radius: 8px !important;
}

/* Card wrapper around Plotly charts */
div[data-testid="stPlotlyChart"] {
    background: #ffffff;
    border: 1px solid var(--border);
    border-radius: 16px;
    padding: 14px 16px 8px 16px;
    box-shadow: 0 6px 20px rgba(20, 33, 54, 0.04);
}

/* Hero Banner */
.hero {
    background: radial-gradient(circle at 85% 20%, rgba(197, 160, 89, 0.18), transparent 45%),
                linear-gradient(125deg, #3d0f20 0%, #5e1931 55%, #142136 100%);
    padding: 48px 44px;
    border-radius: 20px;
    color: white !important;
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
    color: #ebd39c !important;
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
    color: #ffffff !important;
    margin: 14px 0 6px 0;
    letter-spacing: 1px;
    line-height: 1.1;
}

.hero-subtitle {
    color: #e9dfd3 !important;
    font-size: 16px;
    max-width: 600px;
    line-height: 1.5;
}

/* Section Headers */
.section-eyebrow {
    color: #a6823c !important;
    letter-spacing: 3px;
    font-size: 10px;
    font-weight: 700;
    text-transform: uppercase;
    margin-bottom: 4px;
}

.section-title {
    font-family: 'Playfair Display', serif;
    color: var(--burgundy) !important;
    font-size: 28px;
    font-weight: 700;
    margin-top: 0;
    margin-bottom: 16px;
}

.chart-heading {
    font-family: 'DM Sans', sans-serif;
    color: var(--navy) !important;
    font-size: 15px;
    font-weight: 700;
    margin: 6px 0 10px 2px;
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
    color: var(--muted) !important;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 1.4px;
    text-transform: uppercase;
}

.metric-value {
    color: var(--burgundy) !important;
    font-family: 'Playfair Display', serif;
    font-size: clamp(26px, 3vw, 34px);
    font-weight: 700;
    margin: 10px 0 6px 0;
    line-height: 1.15;
}

.metric-sub {
    font-size: 12px;
    color: #3f6b43 !important;
    font-weight: 600;
}

.metric-sub.neutral {
    color: var(--muted) !important;
    font-weight: 500;
}

/* Form Container */
div[data-testid="stForm"] {
    background: var(--surface) !important;
    border: 1px solid var(--border);
    border-radius: 16px;
    padding: 28px;
    box-shadow: 0 6px 22px rgba(20, 33, 54, 0.03);
}

/* Buttons */
.stButton button,
.stDownloadButton button,
div[data-testid="stFormSubmitButton"] button {
    background: var(--burgundy) !important;
    color: #ffffff !important;
    border: 1px solid var(--gold) !important;
    border-radius: 10px;
    font-weight: 600;
    letter-spacing: 0.4px;
    padding: 10px 22px;
    transition: all 0.2s ease;
}

.stButton button p,
.stDownloadButton button p,
div[data-testid="stFormSubmitButton"] button p {
    color: #ffffff !important;
}

.stButton button:hover,
.stDownloadButton button:hover,
div[data-testid="stFormSubmitButton"] button:hover {
    background: var(--burgundy-light) !important;
    box-shadow: 0 4px 12px rgba(94, 25, 49, 0.25);
}

/* Disclaimer Box */
.disclaimer {
    background: #fcf9f2;
    border: 1px solid #e2cfa3;
    border-left: 5px solid var(--gold);
    padding: 22px 24px;
    border-radius: 12px;
    color: #4a4132 !important;
    font-size: 13px;
    line-height: 1.7;
}

/* Footer */
.footer {
    text-align: center;
    color: #7c7267 !important;
    font-size: 11px;
    line-height: 1.9;
    padding: 32px 10px 10px 10px;
    border-top: 1px solid var(--border);
    margin-top: 36px;
    letter-spacing: 0.5px;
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


def format_inr_axis(value):
    """Compact Indian currency labels for chart Y-axes."""
    value = float(value)
    if value == 0:
        return "₹0"
    if abs(value) >= 1_00_00_000:
        cr = value / 1_00_00_000
        return f"₹{cr:.2f} Cr".rstrip("0").rstrip(".") if cr % 1 != 0 else f"₹{cr:.0f} Cr"
    elif abs(value) >= 1_00_000:
        lakh = value / 1_00_000
        return f"₹{lakh:.2f} L".rstrip("0").rstrip(".") if lakh % 1 != 0 else f"₹{lakh:.0f} L"
    elif abs(value) >= 1_000:
        k = value / 1_000
        return f"₹{k:.1f}K" if k % 1 != 0 else f"₹{k:.0f}K"
    else:
        return f"₹{value:,.0f}"


def build_nice_inr_ticks(max_value, target_steps=5):
    """Generate clean, round Y-axis tick values and Indian currency labels."""
    if max_value <= 0:
        return [0, 1000], ["₹0", "₹1K"], [0, 1000]

    raw_step = max_value / target_steps
    magnitude = 10 ** math.floor(math.log10(raw_step))
    residual = raw_step / magnitude

    if residual <= 1.0:
        nice_factor = 1.0
    elif residual <= 2.0:
        nice_factor = 2.0
    elif residual <= 2.5:
        nice_factor = 2.5
    elif residual <= 5.0:
        nice_factor = 5.0
    else:
        nice_factor = 10.0

    step = nice_factor * magnitude
    top_tick = math.ceil(max_value / step) * step

    tickvals = []
    current = 0.0
    while current <= top_tick + (step * 0.001):
        tickvals.append(round(current, 2))
        current += step

    ticktext = [format_inr_axis(v) for v in tickvals]
    y_upper = max(top_tick, max_value * 1.04)
    return tickvals, ticktext, [0, y_upper]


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

        yr_num = (month - 1) // 12 + 1
        mo_in_yr = (month - 1) % 12 + 1

        monthly_records.append({
            "Month": month,
            "Year_Float": month / 12,
            "Period_Label": f"Year {yr_num}, Month {mo_in_yr}",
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
# SIP CALCULATOR INPUTS
# ---------------------------------------------------------

st.markdown("""
<div class="section-eyebrow">STEP 01 · CONFIGURE PARAMETERS</div>
<div class="section-title">Wealth Journey Planner</div>
""", unsafe_allow_html=True)

row1_col1, row1_col2 = st.columns(2, gap="large")

with row1_col1:
    monthly_sip = st.number_input(
        "Initial Monthly SIP (₹)",
        min_value=500,
        max_value=10_00_00_000,
        value=10000,
        step=1000,
        key="wv_monthly_sip",
        help="Starting monthly investment amount."
    )

with row1_col2:
    annual_return = st.number_input(
        "Expected Return (% p.a.)",
        min_value=0.0,
        max_value=40.0,
        value=12.0,
        step=0.5,
        key="wv_annual_return",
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
        key="wv_step_up",
        help="Percentage increase in your monthly SIP every 12 months."
    )

with row2_col2:
    years = st.number_input(
        "Duration (Years)",
        min_value=1,
        max_value=50,
        value=15,
        step=1,
        key="wv_years",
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
# ANALYTICS VIEW SWITCHER (CHARTS + LEDGER)
# ---------------------------------------------------------

st.markdown("""
<div class="section-eyebrow">STEP 03 · DEEP DIVE</div>
<div class="section-title">Portfolio Analytics & Roadmap</div>
""", unsafe_allow_html=True)

selected_view = st.radio(
    "Display Mode",
    [
        "📊 Visual Charts",
        "📋 Year-by-Year Roadmap"
    ],
    horizontal=True,
    key="wv_analytics_view"
)

if selected_view == "📊 Visual Charts":
    st.markdown('<div class="chart-heading">Wealth Growth Trajectory</div>', unsafe_allow_html=True)

    y_tickvals, y_ticktext, y_range = build_nice_inr_ticks(estimated_wealth)

    growth_fig = go.Figure()

    growth_fig.add_trace(go.Scatter(
        x=monthly_df["Year_Float"],
        y=monthly_df["Portfolio Value"],
        customdata=monthly_df["Period_Label"],
        mode="lines",
        name="Estimated Corpus",
        line=dict(color="#5e1931", width=3.5),
        fill="tozeroy",
        fillcolor="rgba(94, 25, 49, 0.10)",
        hovertemplate="<b>%{customdata}</b><br>Estimated Corpus: <b>₹%{y:,.0f}</b><extra></extra>"
    ))

    growth_fig.add_trace(go.Scatter(
        x=monthly_df["Year_Float"],
        y=monthly_df["Investment"],
        customdata=monthly_df["Period_Label"],
        mode="lines",
        name="Total Invested",
        line=dict(color="#c5a059", width=2.5, dash="dash"),
        hovertemplate="Total Invested: <b>₹%{y:,.0f}</b><extra></extra>"
    ))

    growth_fig.update_layout(
        height=410,
        autosize=True,
        template="plotly_white",
        font=dict(family="DM Sans, sans-serif", color="#142136", size=12),
        margin=dict(l=15, r=20, t=40, b=20),
        xaxis_title="Investment Horizon (Years)",
        yaxis_title="Portfolio Value",
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="right",
            x=1,
            font=dict(color="#142136", size=12)
        ),
        hovermode="x unified",
        hoverlabel=dict(
            bgcolor="#ffffff",
            bordercolor="#e6dfd3",
            font=dict(family="DM Sans, sans-serif", color="#142136", size=12)
        ),
        plot_bgcolor="#ffffff",
        paper_bgcolor="#ffffff"
    )

    growth_fig.update_xaxes(
        showgrid=False,
        linecolor="#e6dfd3",
        tickfont=dict(color="#142136"),
        title_font=dict(color="#142136"),
        range=[0, int(years)],
        dtick=1 if years <= 15 else (2 if years <= 30 else 5)
    )
    growth_fig.update_yaxes(
        tickvals=y_tickvals,
        ticktext=y_ticktext,
        range=y_range,
        gridcolor="#f2ede4",
        linecolor="#e6dfd3",
        tickfont=dict(color="#142136"),
        title_font=dict(color="#142136")
    )

    st.plotly_chart(
        growth_fig,
        use_container_width=True,
        config={"displayModeBar": False}
    )

    st.markdown("<div style='height: 10px;'></div>", unsafe_allow_html=True)

    chart_col1, chart_col2 = st.columns(2, gap="large")

    with chart_col1:
        st.markdown('<div class="chart-heading">Principal vs. Compounding Gains</div>', unsafe_allow_html=True)

        pie_fig = go.Figure(data=[go.Pie(
            labels=["Total Invested", "Wealth Generated"],
            values=[total_invested, max(wealth_generated, 0)],
            hole=0.66,
            marker=dict(
                colors=["#c5a059", "#5e1931"],
                line=dict(color="#ffffff", width=3)
            ),
            textinfo="percent",
            textfont=dict(color="#ffffff", size=13, family="DM Sans, sans-serif"),
            hovertemplate="<b>%{label}</b><br>₹%{value:,.0f} (%{percent})<extra></extra>"
        )])

        pie_fig.update_layout(
            height=360,
            autosize=True,
            template="plotly_white",
            font=dict(family="DM Sans, sans-serif", color="#142136"),
            showlegend=True,
            legend=dict(
                orientation="h",
                yanchor="top",
                y=-0.06,
                xanchor="center",
                x=0.5,
                font=dict(color="#142136", size=12)
            ),
            margin=dict(l=15, r=15, t=20, b=45),
            plot_bgcolor="#ffffff",
            paper_bgcolor="#ffffff",
            hoverlabel=dict(
                bgcolor="#ffffff",
                bordercolor="#e6dfd3",
                font=dict(family="DM Sans, sans-serif", color="#142136", size=12)
            ),
            annotations=[dict(
                text=f"<b>{format_inr(estimated_wealth)}</b><br><span style='font-size:11px;color:#6e6862'>Total Corpus</span>",
                x=0.5,
                y=0.5,
                font=dict(size=15, color="#5e1931", family="Playfair Display, serif"),
                showarrow=False
            )]
        )

        st.plotly_chart(
            pie_fig,
            use_container_width=True,
            config={"displayModeBar": False}
        )

    with chart_col2:
        st.markdown('<div class="chart-heading">Monthly SIP Progression (Year-by-Year)</div>', unsafe_allow_html=True)

        sip_tickvals, sip_ticktext, sip_y_range = build_nice_inr_ticks(final_monthly_sip)
        x_step = 1 if years <= 15 else (2 if years <= 30 else 5)

        sip_fig = go.Figure()

        sip_fig.add_trace(go.Bar(
            x=yearly_df["Year"],
            y=yearly_df["Monthly SIP"],
            customdata=yearly_df["Annual Investment"],
            name="Monthly SIP",
            marker=dict(
                color="#5e1931",
                line=dict(width=0)
            ),
            hovertemplate=(
                "<b>Year %{x}</b><br>"
                "Monthly SIP: <b>₹%{y:,.0f}/mo</b><br>"
                "Annual Outlay: ₹%{customdata:,.0f}/yr<extra></extra>"
            )
        ))

        sip_fig.update_layout(
            height=360,
            autosize=True,
            template="plotly_white",
            font=dict(family="DM Sans, sans-serif", color="#142136"),
            xaxis_title="Investment Year",
            yaxis_title="Monthly SIP Amount",
            margin=dict(l=15, r=15, t=20, b=35),
            plot_bgcolor="#ffffff",
            paper_bgcolor="#ffffff",
            bargap=0.28,
            hoverlabel=dict(
                bgcolor="#ffffff",
                bordercolor="#e6dfd3",
                font=dict(family="DM Sans, sans-serif", color="#142136", size=12)
            )
        )

        sip_fig.update_xaxes(
            showgrid=False,
            linecolor="#e6dfd3",
            tickfont=dict(color="#142136"),
            title_font=dict(color="#142136"),
            tickmode="linear",
            tick0=1,
            dtick=x_step,
            range=[0.4, int(years) + 0.6]
        )
        sip_fig.update_yaxes(
            tickvals=sip_tickvals,
            ticktext=sip_ticktext,
            range=sip_y_range,
            gridcolor="#f2ede4",
            linecolor="#e6dfd3",
            tickfont=dict(color="#142136"),
            title_font=dict(color="#142136")
        )

        st.plotly_chart(
            sip_fig,
            use_container_width=True,
            config={"displayModeBar": False}
        )

else:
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
        height=400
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
