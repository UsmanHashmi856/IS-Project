#Streamlit frontend

import streamlit as st
from protocol import run_local_demo


# ---------------------------------------------------------
# Page configuration
# ---------------------------------------------------------
st.set_page_config(
    page_title="Secure Salary Average | MPC",
    page_icon="🔐",
    layout="wide",
    initial_sidebar_state="collapsed",
)


# ---------------------------------------------------------
# Styling
# ---------------------------------------------------------
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&display=swap');

    html, body, [class*="css"] {
        font-family: 'DM Sans', sans-serif;
    }

    .stApp {
        background:
            radial-gradient(circle at 8% 0%, rgba(37, 99, 235, 0.12), transparent 30%),
            radial-gradient(circle at 95% 10%, rgba(14, 165, 233, 0.08), transparent 26%),
            #0B1120;
        color: #E5EDF8;
    }

    .block-container {
        max-width: 1120px;
        padding-top: 2rem;
        padding-bottom: 3rem;
    }

    .hero {
        background: linear-gradient(
            120deg,
            #111827 0%,
            #172B4D 58%,
            #124568 100%
        );
        border: 1px solid #263B59;
        border-radius: 22px;
        padding: 2.2rem 2.4rem;
        margin-bottom: 1.5rem;
        box-shadow: 0 14px 35px rgba(0, 0, 0, 0.22);
    }

    .hero-kicker {
        color: #7DD3FC;
        text-transform: uppercase;
        letter-spacing: 2px;
        font-size: 0.76rem;
        font-weight: 800;
        margin-bottom: 0.7rem;
    }

    .hero h1 {
        color: #F8FAFC;
        font-size: clamp(2rem, 4vw, 2.8rem);
        line-height: 1.12;
        margin: 0 0 0.7rem 0;
        font-weight: 800;
    }

    .hero p {
        color: #C4D5E8;
        font-size: 1rem;
        line-height: 1.65;
        max-width: 760px;
        margin: 0;
    }

    .section-heading {
        color: #E5EDF8;
        font-size: 1.35rem;
        font-weight: 800;
        margin: 1.2rem 0 0.25rem 0;
    }

    .section-subtitle {
        color: #94A3B8;
        font-size: 0.94rem;
        margin-bottom: 1rem;
    }

    div[data-testid="stForm"] {
        background: #141E30;
        border: 1px solid #26364F;
        border-radius: 18px;
        padding: 1.3rem 1.4rem 1rem 1.4rem;
        box-shadow: 0 7px 24px rgba(0, 0, 0, 0.16);
    }

    .participant-card {
        background: #101A2B;
        border: 1px solid #26364F;
        border-radius: 14px;
        padding: 1rem;
        margin-bottom: 0.7rem;
    }

    .participant-label {
        color: #DCEBFA;
        font-weight: 700;
        font-size: 0.98rem;
        margin-bottom: 0.5rem;
    }

    div[data-testid="stNumberInput"] input {
        background: #0B1424;
        color: #F1F5F9;
        border-color: #33465F;
        font-weight: 600;
    }

    div[data-testid="stNumberInput"] button {
        background: #1B2A40;
        color: #DCEBFA;
        border-color: #33465F;
    }

    div.stButton > button,
    div[data-testid="stFormSubmitButton"] > button {
        border-radius: 10px;
        min-height: 2.8rem;
        font-weight: 700;
        border: 1px solid #38BDF8;
    }

    div[data-testid="stFormSubmitButton"] > button {
        background: #0284C7;
        color: white;
    }

    div[data-testid="stFormSubmitButton"] > button:hover {
        background: #0369A1;
        color: white;
        border-color: #38BDF8;
    }

    .result-card {
        background: linear-gradient(145deg, #17243A, #121C2E);
        border: 1px solid #2B405D;
        border-radius: 17px;
        padding: 1.3rem 1.4rem;
        box-shadow: 0 8px 25px rgba(0, 0, 0, 0.18);
        min-height: 145px;
    }

    .result-label {
        color: #94A3B8;
        font-size: 0.86rem;
        font-weight: 700;
        margin-bottom: 0.65rem;
    }

    .result-value {
        color: #7DD3FC;
        font-size: clamp(1.6rem, 3vw, 2.15rem);
        font-weight: 800;
        overflow-wrap: anywhere;
    }

    .result-caption {
        color: #8496AE;
        font-size: 0.78rem;
        margin-top: 0.45rem;
    }

    .workflow-card {
        background: #141E30;
        border: 1px solid #2B405D;
        border-radius: 15px;
        padding: 1rem 1.1rem;
        min-height: 150px;
        margin-bottom: 0.8rem;
    }

    .workflow-number {
        color: #38BDF8;
        font-size: 0.8rem;
        font-weight: 800;
        letter-spacing: 1px;
        margin-bottom: 0.5rem;
    }

    .workflow-title {
        color: #E5EDF8;
        font-size: 1rem;
        font-weight: 800;
        margin-bottom: 0.4rem;
    }

    .workflow-description {
        color: #A9B8CC;
        font-size: 0.86rem;
        line-height: 1.5;
    }

    .workflow-status {
        color: #7DD3FC;
        font-size: 0.76rem;
        font-weight: 700;
        margin-top: 0.7rem;
    }

    .info-panel {
        background: #111F33;
        border: 1px solid #263F5D;
        border-radius: 15px;
        padding: 1rem 1.2rem;
        color: #C7D8EB;
        line-height: 1.6;
        margin-top: 1rem;
    }

    .info-panel strong {
        color: #7DD3FC;
    }

    .footer {
        color: #64748B;
        text-align: center;
        font-size: 0.82rem;
        padding-top: 2rem;
    }

    div[data-testid="stAlert"] {
        border-radius: 12px;
    }

    div[data-testid="stTabs"] button {
        color: #A9B8CC;
    }

    div[data-testid="stTabs"] button[aria-selected="true"] {
        color: #7DD3FC;
    }

    hr {
        border-color: #26364F;
    }
    </style>
    """,
    unsafe_allow_html=True,
)


# ---------------------------------------------------------
# Session state
# ---------------------------------------------------------
for key in ("salary_1", "salary_2", "salary_3"):
    if key not in st.session_state:
        st.session_state[key] = 0

if "calculation_result" not in st.session_state:
    st.session_state.calculation_result = None

if "calculation_error" not in st.session_state:
    st.session_state.calculation_error = None

if "calculation_inputs" not in st.session_state:
    st.session_state.calculation_inputs = None


def clear_calculation():
    st.session_state.calculation_result = None
    st.session_state.calculation_error = None
    st.session_state.calculation_inputs = None

    for key in ("salary_1", "salary_2", "salary_3"):
        st.session_state[key] = 0


# ---------------------------------------------------------
# Header
# ---------------------------------------------------------
st.markdown(
    """
    <div class="hero">
        <div class="hero-kicker">Information Security Project · MPC</div>
        <h1>Secure Salary Average</h1>
        <p>
            Calculate the combined salary and average of three participants
            using a Shamir Secret Sharing-based secure aggregation protocol.
            The backend performs the cryptographic workflow and returns
            the aggregate result.
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)


# ---------------------------------------------------------
# Project facts
# ---------------------------------------------------------
fact1, fact2, fact3 = st.columns(3)

with fact1:
    st.metric("Participants", "3")

with fact2:
    st.metric("Protocol", "Shamir Secret Sharing")

with fact3:
    st.metric("Execution", "Local simulation")


# ---------------------------------------------------------
# Salary input form
# ---------------------------------------------------------
st.markdown(
    '<div class="section-heading">Participant information</div>',
    unsafe_allow_html=True,
)

st.markdown(
    '<div class="section-subtitle">'
    'Enter a non-negative whole-number salary for each participant.'
    '</div>',
    unsafe_allow_html=True,
)

with st.form("salary_calculation_form", clear_on_submit=False):

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown(
            """
            <div class="participant-card">
                <div class="participant-label">Participant 1</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        salary1 = st.number_input(
            "Participant 1 salary",
            min_value=0,
            step=1,
            format="%d",
            key="salary_1",
            label_visibility="collapsed",
            help="Enter a non-negative whole-number salary.",
        )

    with col2:
        st.markdown(
            """
            <div class="participant-card">
                <div class="participant-label">Participant 2</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        salary2 = st.number_input(
            "Participant 2 salary",
            min_value=0,
            step=1,
            format="%d",
            key="salary_2",
            label_visibility="collapsed",
            help="Enter a non-negative whole-number salary.",
        )

    with col3:
        st.markdown(
            """
            <div class="participant-card">
                <div class="participant-label">Participant 3</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        salary3 = st.number_input(
            "Participant 3 salary",
            min_value=0,
            step=1,
            format="%d",
            key="salary_3",
            label_visibility="collapsed",
            help="Enter a non-negative whole-number salary.",
        )

    calculate = st.form_submit_button(
        "Calculate Secure Average",
        type="primary",
        use_container_width=True,
    )


# ---------------------------------------------------------
# Run backend protocol
# ---------------------------------------------------------
if calculate:

    salaries = [salary1, salary2, salary3]

    st.session_state.calculation_result = None
    st.session_state.calculation_error = None
    st.session_state.calculation_inputs = None

    if any(
        not isinstance(value, int)
        or isinstance(value, bool)
        or value < 0
        for value in salaries
    ):
        st.session_state.calculation_error = (
            "All salaries must be non-negative whole numbers."
        )

    else:
        try:
            with st.spinner("Running the secure aggregation protocol..."):

                total, average = run_local_demo(salaries)

            st.session_state.calculation_result = (total, average)
            st.session_state.calculation_inputs = salaries

        except (ValueError, TypeError) as error:
            st.session_state.calculation_error = str(error)

        except Exception:
            st.session_state.calculation_error = (
                "The calculation could not be completed. "
                "Check the backend configuration and try again."
            )


# ---------------------------------------------------------
# Workflow explanation
# ---------------------------------------------------------
st.markdown("---")

st.markdown(
    '<div class="section-heading">Protocol workflow</div>',
    unsafe_allow_html=True,
)

st.markdown(
    '<div class="section-subtitle">'
    'These are the main stages of the secure aggregation protocol.'
    '</div>',
    unsafe_allow_html=True,
)

calculation_completed = (
    st.session_state.calculation_result is not None
)

workflow_steps = [
    (
        "01",
        "Secret sharing",
        "Each salary is split into shares using Shamir Secret Sharing.",
    ),
    (
        "02",
        "Key exchange",
        "Participants generate exchange keys and derive shared keys.",
    ),
    (
        "03",
        "Authentication",
        "ECDSA signatures are used to verify exchange keys.",
    ),
    (
        "04",
        "Encrypted exchange",
        "AES-GCM protects the shares sent between participants.",
    ),
    (
        "05",
        "Aggregation",
        "Each participant combines the shares they receive.",
    ),
    (
        "06",
        "Reconstruction",
        "The aggregate shares reconstruct the combined salary.",
    ),
]

for row_start in (0, 3):

    workflow_columns = st.columns(3)

    for index, column in enumerate(workflow_columns):

        step = workflow_steps[row_start + index]

        number, title, description = step

        with column:

            status_text = (
                "✓ Protocol completed"
                if calculation_completed
                else "Protocol stage"
            )

            st.markdown(
                f"""
                <div class="workflow-card">
                    <div class="workflow-number">STEP {number}</div>
                    <div class="workflow-title">{title}</div>
                    <div class="workflow-description">{description}</div>
                    <div class="workflow-status">{status_text}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )


st.caption(
    "Workflow shown for explanation. The current backend executes the "
    "protocol internally through one function call."
)


# ---------------------------------------------------------
# Results
# ---------------------------------------------------------
if st.session_state.calculation_error:

    st.error(
        f"Calculation failed: {st.session_state.calculation_error}"
    )


if st.session_state.calculation_result is not None:

    total, average = st.session_state.calculation_result

    st.markdown("---")

    st.markdown(
        '<div class="section-heading">Calculation results</div>',
        unsafe_allow_html=True,
    )

    st.markdown(
        '<div class="section-subtitle">'
        'The backend protocol completed successfully. '
        'The following values are the aggregate results.'
        '</div>',
        unsafe_allow_html=True,
    )

    result_col1, result_col2 = st.columns(2)

    with result_col1:

        st.markdown(
            f"""
            <div class="result-card">
                <div class="result-label">COMBINED SALARY</div>
                <div class="result-value">{total:,.0f}</div>
                <div class="result-caption">
                    Sum of the three participant salaries
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with result_col2:

        st.markdown(
            f"""
            <div class="result-card">
                <div class="result-label">AVERAGE SALARY</div>
                <div class="result-value">{average:,.2f}</div>
                <div class="result-caption">
                    Combined salary divided by 3
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.success("Calculation completed successfully.")


    # -----------------------------------------------------
    # Calculation breakdown
    # -----------------------------------------------------
    st.markdown(
        '<div class="section-heading">Calculation breakdown</div>',
        unsafe_allow_html=True,
    )

    st.markdown(
        '<div class="section-subtitle">'
        'This explains the arithmetic behind the final result.'
        '</div>',
        unsafe_allow_html=True,
    )

    salaries = st.session_state.calculation_inputs

    with st.container(border=True):

        st.markdown("**Combined salary**")

        st.code(
            f"{salaries[0]:,} + "
            f"{salaries[1]:,} + "
            f"{salaries[2]:,} = {total:,}",
            language="text",
        )

        st.markdown("**Average salary**")

        st.code(
            f"{total:,} / 3 = {average:,.2f}",
            language="text",
        )

        st.caption(
            "The arithmetic is shown for explanation. "
            "The combined total above was returned by the backend protocol."
        )


    # -----------------------------------------------------
    # Security explanation
    # -----------------------------------------------------
    with st.expander("How the cryptographic components work"):

        st.markdown(
            """
            **Shamir Secret Sharing**

            Each salary is split into multiple shares. The protocol
            aggregates the shares and reconstructs the combined salary.

            **ECDH key exchange**

            Participants derive shared encryption keys using their
            private keys and the other participant's public keys.

            **ECDSA authentication**

            Signatures are used to verify that exchange keys have
            not been modified.

            **AES-GCM secure channel**

            Shares are encrypted and authenticated before they are
            processed by the receiving participant.

            **Session identification**

            A session ID distinguishes one calculation session
            from another and helps reject packets from another session.
            """
        )


    # -----------------------------------------------------
    # Reset button
    # -----------------------------------------------------
    st.button(
        "Clear results and start again",
        on_click=clear_calculation,
        use_container_width=True,
    )


# ---------------------------------------------------------
# Project explanation
# ---------------------------------------------------------
st.markdown("---")

st.markdown(
    """
    <div class="info-panel">
        <strong>About this demonstration</strong><br>
        This project demonstrates secure salary aggregation using
        Shamir Secret Sharing, ECDH, ECDSA, and AES-GCM.

        The Streamlit interface calls the backend's
        run_local_demo() function to execute the protocol.

        The current backend simulates all three participants in one
        Python process. It demonstrates the cryptographic workflow,
        but it is not a deployment where three independently operated
        machines communicate over a network.
    </div>
    """,
    unsafe_allow_html=True,
)


# ---------------------------------------------------------
# Footer
# ---------------------------------------------------------
st.markdown(
    """
    <div class="footer">
        Information Security Project · Secure Salary Average using MPC
    </div>
    """,
    unsafe_allow_html=True,
)
