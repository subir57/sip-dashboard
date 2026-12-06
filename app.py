
# ==========================================================
# GOOGLE SHEETS CONTACT FORM
# ==========================================================

import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import requests
import re


def save_lead_to_google_sheet(data):
    import requests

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
                f"Google returned an unexpected response. "
                f"HTTP status: {response.status_code}. "
                f"Response: {response.text[:300]}"
            )

        if result.get("success"):
            return True, "Saved successfully"

        return False, result.get("error", "Google Apps Script rejected the submission.")

    except requests.exceptions.Timeout:
        return False, "Google Apps Script timed out."

    except requests.exceptions.RequestException as error:
        return False, f"Network error: {str(error)}"

    except Exception as error:
        return False, f"Unexpected error: {str(error)}"



st.markdown("---")

st.markdown("## LET'S PLAN YOUR FINANCIAL FUTURE")
st.write("Share your details and investment goals.")

with st.container(border=True):

    with st.form("google_sheets_contact_form", clear_on_submit=True):

        col1, col2 = st.columns(2)

        with col1:
            lead_name = st.text_input("Full Name *")

        with col2:
            lead_email = st.text_input("Email Address *")

        col3, col4 = st.columns(2)

        with col3:
            lead_phone = st.text_input("Mobile Number")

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

        lead_message = st.text_area("Your Message")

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
                    if save_lead_to_google_sheet(lead_data):
                        st.success(
                            "Thank you! Your enquiry was submitted successfully."
                        )
                    else:
                        st.error("Submission failed. Please try again.")
