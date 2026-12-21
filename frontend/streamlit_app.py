
import streamlit as st
import streamlit.components.v1 as components
import requests


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Cyber Threat Detection",
    page_icon="🛡️",
    layout="wide"
)

API_URL = "http://127.0.0.1:8000/predict"


# --------------------------------------------------
# SESSION STATE
# --------------------------------------------------

defaults = {
    "page": "home",
    "step": 1,
    "show_review": False,
    "prediction_result": None,

    # Step 1: Threat Characteristics
    "threat_type": "Ransomware",
    "threat_actor_sophistication": "High",
    "initial_access_vector": "Email / Spearphishing",
    "is_targeted_attack": "Yes",
    "is_zero_day": "No",

    # Step 2: Organisation Profile
    "org_size": "Large",
    "org_sector": "Technology",
    "soc_model": "In-House SOC",
    "soc_shift_coverage": "24x7",
    "targeted_asset_criticality": "High",
    "ot_ics_environment": "No",

    # Step 3: Security Infrastructure
    "has_threat_hunting_team": "Yes",
    "siem_deployed": "Yes",
    "edr_deployed": "Yes",
    "ndr_deployed": "No",
    "ueba_deployed": "No",
    "soar_deployed": "No",
    "soc_analyst_count": 10,
    "mean_daily_alerts": 100,
    "threat_intel_feed_count": 5,
    "network_segmentation_level": "Medium",
    "alert_fatigue_score": 5.0,

    # Step 4: Threat Behaviour and History
    "lateral_movement_before_detection": "No",
    "data_staged_pre_detection": "No",
    "stealth_score": 5.0,
    "endpoint_monitoring_coverage_pct": 80.0,
    "log_retention_days": 90,
    "similar_incidents_past_90d": 2,
    "days_since_last_pentest": 90,
    "patch_compliance_pct": 80.0,
    "prior_incidents_past_2yr": 3
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value


# --------------------------------------------------
# NAVIGATION FUNCTIONS
# --------------------------------------------------

def navigate_to_top():
    st.session_state.scroll_to_top = True
    st.rerun()


def go_home():
    st.session_state.page = "home"
    st.session_state.step = 1
    st.session_state.show_review = False


def start_prediction():
    st.session_state.page = "prediction"
    st.session_state.step = 1
    st.session_state.show_review = False
    st.session_state.prediction_result = None


# --------------------------------------------------
# CUSTOM DESIGN
# --------------------------------------------------

st.markdown("""
<style>

.stApp {
    background-color: #0B1624;
    color: #F1F5F9;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1150px;
}

h1, h2, h3 {
    color: #F1F5F9;
}

.main-title {
    font-size: 58px !important;
    font-weight: 900 !important;
    color: #55D6BE !important;
    line-height: 1.2 !important;
    margin-bottom: 20px;
}

.subtitle {
    color: #A9B8C8;
    font-size: 16px;
}

.section-card {
    background-color: #172B40;
    padding: 24px;
    border-radius: 14px;
    border: 1px solid #29445C;
    margin-bottom: 18px;
}

.metric-card {
    background-color: #172B40;
    padding: 25px;
    border-radius: 14px;
    border: 1px solid #29445C;
    text-align: center;
}

div.stButton > button {
    background-color: #27B69B;
    color: #071A25;
    border: none;
    border-radius: 9px;
    font-weight: 700;
    padding: 10px 22px;
}

div.stButton > button:hover {
    background-color: #55D6BE;
    color: #071A25;
}

[data-testid="stMetricValue"] {
    color: #55D6BE;
}

label {
    color: #F1F5F9 !important;
}

</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# HEADER
# --------------------------------------------------

st.markdown("""
<p class="subtitle">CYBERSECURITY • MACHINE LEARNING</p>
""", unsafe_allow_html=True)


# --------------------------------------------------
# HOME PAGE
# --------------------------------------------------

if st.session_state.page == "home":

    st.markdown(
        '<h1 class="main-title">Cyber Threat Detection Delay Prediction</h1>',
        unsafe_allow_html=True
    )

    st.markdown("""
    <p class="subtitle">
    A predictive framework for estimating the time taken
    to identify cyber threats.
    </p>
    """, unsafe_allow_html=True)

    st.markdown("---")

    st.markdown("## Project Overview")

    st.markdown("""
    <div class="section-card">
    Cybersecurity teams face challenges in identifying active
    threats within organisations.

    This project uses historical cyber incident data and
    machine learning to estimate the number of hours between
    initial compromise and the first identification of a threat.

    The prediction considers threat characteristics,
    organisational details, security infrastructure,
    and threat behaviour.
    </div>
    """, unsafe_allow_html=True)

    st.markdown("## What This Application Does")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("""
        <div class="section-card">
        <h3>🛡️ Threat Analysis</h3>
        <p>Enter details about the threat and its characteristics.</p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="section-card">
        <h3>🏢 Organisation Profile</h3>
        <p>Provide organisational and security infrastructure details.</p>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
        <div class="section-card">
        <h3>📊 Prediction</h3>
        <p>Receive an estimated detection delay in hours and days.</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("---")

    st.markdown("### Ready to estimate a detection delay?")

    if st.button("Start Prediction →", type="primary"):
        start_prediction()
        navigate_to_top()


# --------------------------------------------------
# PREDICTION PAGE
# --------------------------------------------------

elif st.session_state.page == "prediction":

    if not st.session_state.show_review:

        st.markdown(
            '<p class="main-title">Threat Assessment</p>',
            unsafe_allow_html=True
        )

        step = st.session_state.step

        step_names = {
            1: "Threat Characteristics",
            2: "Organisation Profile",
            3: "Security Infrastructure",
            4: "Threat Behaviour & History"
        }

        st.progress(step / 4)

        st.markdown(
            f"### Step {step} of 4 — {step_names[step]}"
        )

        st.markdown("---")

        # ------------------------------------------
        # STEP 1: THREAT CHARACTERISTICS
        # ------------------------------------------

        if step == 1:

            st.selectbox(
                "Threat Type",
                [
                    "APT", "Credential Stuffing", "DDoS",
                    "Data Exfiltration", "Insider Threat",
                    "Malware", "Phishing", "Ransomware",
                    "Supply Chain Attack", "Zero-Day Exploit"
                ],
                key="threat_type"
            )

            st.selectbox(
                "Threat Actor Sophistication",
                ["High", "Low", "Medium", "Nation-State"],
                key="threat_actor_sophistication"
            )

            st.selectbox(
                "Initial Access Vector",
                [
                    "Drive-by Download",
                    "Email / Spearphishing",
                    "Physical / Insider",
                    "Remote Service Exploit",
                    "Supply Chain Compromise",
                    "Trusted Relationship",
                    "VPN / Remote Access",
                    "Web Exploit"
                ],
                key="initial_access_vector"
            )

            st.selectbox(
                "Is this a targeted attack?",
                ["Yes", "No"],
                key="is_targeted_attack"
            )

            st.selectbox(
                "Is this a zero-day attack?",
                ["Yes", "No"],
                key="is_zero_day"
            )

        # ------------------------------------------
        # STEP 2: ORGANISATION PROFILE
        # ------------------------------------------

        elif step == 2:

            st.selectbox(
                "Organisation Size",
                ["Small", "Medium", "Large", "Enterprise"],
                key="org_size"
            )

            st.selectbox(
                "Organisation Sector",
                [
                    "Education",
                    "Energy & Utilities",
                    "Finance & Banking",
                    "Government & Defence",
                    "Healthcare",
                    "Manufacturing",
                    "Retail & E-Commerce",
                    "Technology"
                ],
                key="org_sector"
            )

            st.selectbox(
                "SOC Model",
                ["Hybrid", "In-House SOC", "MSSP", "No SOC"],
                key="soc_model"
            )

            st.selectbox(
                "SOC Shift Coverage",
                ["No Coverage", "8x5", "12x5", "24x7"],
                key="soc_shift_coverage"
            )

            st.selectbox(
                "Targeted Asset Criticality",
                ["Low", "Medium", "High", "Critical"],
                key="targeted_asset_criticality"
            )

            st.selectbox(
                "OT / ICS Environment",
                ["Yes", "No"],
                key="ot_ics_environment"
            )

        # ------------------------------------------
        # STEP 3: SECURITY INFRASTRUCTURE
        # ------------------------------------------

        elif step == 3:

            st.markdown("#### Security Team")

            st.selectbox(
                "Threat Hunting Team Available?",
                ["Yes", "No"],
                key="has_threat_hunting_team"
            )

            st.number_input(
                "Number of SOC Analysts",
                min_value=0,
                step=1,
                key="soc_analyst_count"
            )

            st.markdown("#### Security Tools")

            for label, key in [
                ("SIEM Deployed", "siem_deployed"),
                ("EDR Deployed", "edr_deployed"),
                ("NDR Deployed", "ndr_deployed"),
                ("UEBA Deployed", "ueba_deployed"),
                ("SOAR Deployed", "soar_deployed")
            ]:
                st.selectbox(
                    label,
                    ["Yes", "No"],
                    key=key
                )

            st.markdown("#### Security Metrics")

            st.number_input(
                "Mean Daily Alerts",
                min_value=27,
                max_value=20000,
                step=1,
                key="mean_daily_alerts"
            )

            st.number_input(
                "Threat Intelligence Feed Count",
                min_value=0,
                step=1,
                key="threat_intel_feed_count"
            )

            st.selectbox(
                "Network Segmentation Level",
                ["Low", "Medium", "High"],
                key="network_segmentation_level"
            )

            st.number_input(
                "Alert Fatigue Score",
                min_value=1.0,
                max_value=10.0,
                step=0.1,
                key="alert_fatigue_score"
            )

        # ------------------------------------------
        # STEP 4: THREAT BEHAVIOUR & HISTORY
        # ------------------------------------------

        elif step == 4:

            st.markdown("#### Threat Behaviour")

            st.selectbox(
                "Lateral Movement Before Detection?",
                ["Yes", "No"],
                key="lateral_movement_before_detection"
            )

            st.selectbox(
                "Data Staged Before Detection?",
                ["Yes", "No"],
                key="data_staged_pre_detection"
            )

            st.number_input(
                "Stealth Score",
                min_value=1.0,
                max_value=10.0,
                step=0.1,
                key="stealth_score"
            )

            st.markdown("#### Monitoring & History")

            st.number_input(
                "Endpoint Monitoring Coverage (%)",
                min_value=0.0,
                max_value=100.0,
                step=1.0,
                key="endpoint_monitoring_coverage_pct"
            )

            st.number_input(
                "Log Retention (Days)",
                min_value=7,
                max_value=365,
                step=1,
                key="log_retention_days"
            )

            st.number_input(
                "Similar Incidents in Past 90 Days",
                min_value=0,
                step=1,
                key="similar_incidents_past_90d"
            )

            st.number_input(
                "Days Since Last Penetration Test",
                min_value=0,
                step=1,
                key="days_since_last_pentest"
            )

            st.number_input(
                "Patch Compliance (%)",
                min_value=0.0,
                max_value=100.0,
                step=1.0,
                key="patch_compliance_pct"
            )

            st.number_input(
                "Prior Incidents in Past 2 Years",
                min_value=0,
                step=1,
                key="prior_incidents_past_2yr"
            )

        # ------------------------------------------
        # NAVIGATION
        # ------------------------------------------

        st.markdown("---")

        col1, col2 = st.columns(2)

        with col1:

            if st.button("← Previous", disabled=(step == 1)):
                st.session_state.step -= 1
                navigate_to_top()

        with col2:

            if step < 4:

                if st.button("Next Step →", type="primary"):
                    st.session_state.step += 1
                    navigate_to_top()

            else:

                if st.button("Review Inputs →", type="primary"):
                    st.session_state.show_review = True
                    navigate_to_top()

        if st.button("Back to Home"):
            go_home()
            navigate_to_top()


    # --------------------------------------------------
    # REVIEW PAGE
    # --------------------------------------------------

    else:

        st.markdown(
            '<p class="main-title">Review Your Inputs</p>',
            unsafe_allow_html=True
        )

        st.markdown(
            "Check the information before generating your prediction."
        )

        input_keys = [
            "is_targeted_attack",
            "is_zero_day",
            "org_size",
            "soc_analyst_count",
            "soc_shift_coverage",
            "alert_fatigue_score",
            "mean_daily_alerts",
            "has_threat_hunting_team",
            "siem_deployed",
            "edr_deployed",
            "ndr_deployed",
            "ueba_deployed",
            "threat_intel_feed_count",
            "soar_deployed",
            "lateral_movement_before_detection",
            "data_staged_pre_detection",
            "stealth_score",
            "targeted_asset_criticality",
            "endpoint_monitoring_coverage_pct",
            "network_segmentation_level",
            "log_retention_days",
            "ot_ics_environment",
            "similar_incidents_past_90d",
            "days_since_last_pentest",
            "patch_compliance_pct",
            "prior_incidents_past_2yr",
            "threat_type",
            "threat_actor_sophistication",
            "initial_access_vector",
            "org_sector",
            "soc_model"
        ]

        st.markdown("### Submitted Information")

        # Display all 31 inputs
        for key in input_keys:
            label = key.replace("_", " ").title()
            st.write(f"**{label}:** {st.session_state[key]}")

        st.markdown("---")

        col1, col2 = st.columns(2)

        with col1:

            if st.button("← Back to Edit"):
                st.session_state.show_review = False
                navigate_to_top()

        with col2:

            if st.button("Predict Detection Time", type="primary"):

                payload = {
                    key: st.session_state[key]
                    for key in input_keys
                }

                try:

                    with st.spinner("Generating prediction..."):

                        response = requests.post(
                            API_URL,
                            json=payload,
                            timeout=60
                        )

                    if response.status_code == 200:

                        st.session_state.prediction_result = (
                            response.json()
                        )

                        st.session_state.page = "result"
                        navigate_to_top()

                    else:

                        try:
                            error_detail = response.json().get(
                                "detail", response.text
                            )

                        except ValueError:
                            error_detail = response.text

                        st.error(
                            f"API Error ({response.status_code}): "
                            f"{error_detail}"
                        )

                except requests.exceptions.ConnectionError:

                    st.error(
                        "Cannot connect to FastAPI. "
                        "Please start the backend server first."
                    )

                except requests.exceptions.Timeout:

                    st.error(
                        "The prediction request timed out. "
                        "Please try again."
                    )

                except requests.exceptions.RequestException as error:

                    st.error(f"Request error: {error}")


# --------------------------------------------------
# RESULT PAGE
# --------------------------------------------------

elif st.session_state.page == "result":

    st.markdown(
        '<p class="main-title">Prediction Results</p>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<p class="subtitle">YOUR ESTIMATED DETECTION DELAY</p>',
        unsafe_allow_html=True
    )

    result = st.session_state.prediction_result

    if result is not None:

        hours = result["estimated_detection_delay_hours"]
        days = result["estimated_detection_delay_days"]

        st.success("Prediction generated successfully!")

        col1, col2 = st.columns(2)

        with col1:

            st.metric(
                "Estimated Detection Delay",
                f"{hours:,.2f} Hours"
            )

        with col2:

            st.metric(
                "Estimated Duration",
                f"{days:,.2f} Days"
            )

        st.markdown("---")

        st.markdown("""
        <div class="section-card">
        <h3>About This Prediction</h3>
        The estimated detection delay is generated using our
        trained CatBoost machine learning model, based on the
        provided threat characteristics and organisational
        security information.
        </div>
        """, unsafe_allow_html=True)

    else:

        st.warning("No prediction result is available.")

    if st.button("Start New Assessment", type="primary"):
        start_prediction()
        navigate_to_top()

    if st.button("Back to Home"):
        go_home()
        navigate_to_top()


# --------------------------------------------------
# SCROLL TO TOP AFTER PAGE RENDER
# --------------------------------------------------

if st.session_state.pop("scroll_to_top", False):

    components.html(
        """
        <script>
        function scrollPageToTop() {

            const doc = window.parent.document;

            const selectors = [
                '[data-testid="stAppViewContainer"]',
                'section.main',
                '[data-testid="stMain"]',
                '[data-testid="stMainBlockContainer"]'
            ];

            selectors.forEach(selector => {

                const element = doc.querySelector(selector);

                if (element) {
                    element.scrollTo({
                        top: 0,
                        left: 0,
                        behavior: "instant"
                    });
                }
            });

            window.parent.scrollTo(0, 0);
        }

        requestAnimationFrame(() => {
            requestAnimationFrame(scrollPageToTop);
        });

        setTimeout(scrollPageToTop, 200);
        setTimeout(scrollPageToTop, 500);

        </script>
        """,
        height=0
    )
