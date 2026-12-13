
import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from io import BytesIO

# ==========================================
# APPLICATION SETTINGS
# ==========================================

st.set_page_config(
    page_title="Pharma AI Studio",
    page_icon="⚗️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================
# PROFESSIONAL DESIGN
# ==========================================

st.markdown("""
<style>

.stApp {
    background-color: #F4F8FC;
    color: #183047;
}

[data-testid="stSidebar"] {
    background-color: #E3EEF5;
}

[data-testid="stSidebar"] * {
    color: #183047;
}

.main-header {
    background: linear-gradient(
        120deg, #0F2341, #007F85
    );
    padding: 35px;
    border-radius: 15px;
    color: white;
    text-align: center;
    margin-bottom: 25px;
}

.tool-card {
    background-color: white;
    padding: 22px;
    border-radius: 12px;
    border: 1px solid #D5E2EB;
    min-height: 145px;
    color: #183047;
}

.footer {
    background-color: #0F2341;
    color: white;
    text-align: center;
    padding: 15px;
    border-radius: 10px;
    margin-top: 40px;
}

/* Hide toolbar where supported; keep sidebar toggle accessible. */
[data-testid="stToolbarActions"], [data-testid="stAppToolbar"] [data-testid="stToolbarActions"], #MainMenu, .stDeployButton {
    display: none !important;
}
/* Style only dashboard buttons, not calculator controls. */
.st-key-dashboard_cards div[data-testid="stButton"] > button {
    width: 100%;
    min-height: 145px;
    border-radius: 12px;
    background: white;
    color: #183047;
    border: 1px solid #D5E2EB;
    padding: 20px;
    text-align: left;
    transition: background-color .2s, border-color .2s, box-shadow .2s;
}
.st-key-dashboard_cards div[data-testid="stButton"] > button:not(:disabled):hover {
    background: #E0F2F1;
    border-color: #007F85;
    color: #007F85;
    box-shadow: 0 4px 12px rgba(0,0,0,.12);
}
.st-key-dashboard_cards div[data-testid="stButton"] > button:disabled {
    opacity: .65;
}
</style>
""", unsafe_allow_html=True)

# ==========================================
# MAIN HEADER
# ==========================================

st.markdown("""
<div class="main-header">
    <h1>⚗ PHARMA AI STUDIO</h1>
    <h3>One Platform. Unlimited Pharmaceutical
    Possibilities.</h3>
    <p>Developed by Dr. Anwar Shaikh</p>
    <p>Education | Research | Innovation</p>
</div>
""", unsafe_allow_html=True)

# ==========================================
# SIDEBAR
# ==========================================

st.sidebar.title("⚗ Pharma AI Studio")

st.sidebar.caption("Version 2.0")

if "active_module" not in st.session_state:
    st.session_state.active_module = "Dashboard"

def open_module(module_name):
    st.session_state.active_module = module_name

menu = st.sidebar.radio(
    "Select a module",
    [
        "Dashboard",
        "Concentration Calculator",
        "Dilution Calculator",
        "BMI Calculator",
        "UV Calibration Curve",
        "FTIR Spectra Generator",
        "Dissolution Analyzer",
        "About"
    ],
    key="active_module"
)

st.sidebar.divider()

st.sidebar.info(
    "Developed by Dr. Anwar Shaikh\n\n"
    "For pharmaceutical education and research."
)

# ==========================================
# GRAPH DOWNLOAD FUNCTION
# ==========================================

def download_graph(fig, filename):

    buffer = BytesIO()

    fig.savefig(
        buffer,
        format="jpg",
        dpi=300,
        bbox_inches="tight"
    )

    buffer.seek(0)

    st.download_button(
        label="Download HD Graph",
        data=buffer.getvalue(),
        file_name=filename,
        mime="image/jpeg",
        on_click="ignore"
    )

# ==========================================
# MODULE 1: DASHBOARD
# ==========================================

if menu == "Dashboard":
    st.header("Pharmaceutical Workspace")
    st.write("Click any available module below to get started.")

    tools = [
        ("🧪 Concentration Calculator", "Calculate percentage concentration.", "Concentration Calculator"),
        ("💧 Dilution Calculator", "Calculate dilution using C1V1 = C2V2.", "Dilution Calculator"),
        ("⚖ BMI Calculator", "Calculate body mass index.", "BMI Calculator"),
        ("📈 UV Calibration Curve", "Regression equation and R-squared.", "UV Calibration Curve"),
        ("📊 FTIR Spectra Generator", "Generate illustrative FTIR spectra.", "FTIR Spectra Generator"),
        ("💊 Dissolution Analyzer", "Analyze percentage drug release.", "Dissolution Analyzer"),
        ("🧬 Molecular Viewer", "Coming in a future version.", None),
        ("🎬 Educational Video Maker", "Coming in a future version.", None),
        ("🤖 AI Research Assistant", "Coming in a future version.", None),
    ]

    with st.container(key="dashboard_cards"):
        for i in range(0, len(tools), 3):
            columns = st.columns(3)
            for j, (col, tool) in enumerate(zip(columns, tools[i:i+3])):
                title, description, module = tool
                with col:
                    st.button(
                        f"**{title}**\n\n{description}",
                        key=f"dashboard_card_{i+j}",
                        use_container_width=True,
                        disabled=module is None,
                        on_click=open_module if module else None,
                        args=(module,) if module else (),
                    )

# ==========================================
# MODULE 2: CONCENTRATION CALCULATOR
# ==========================================

elif menu == "Concentration Calculator":

    st.header("🧪 Concentration Calculator")

    st.latex(
        r"\%w/v = \frac{Weight\;(g)}"
        r"{Volume\;(mL)} \times 100"
    )

    weight = st.number_input(
        "Weight of solute (g)",
        min_value=0.0,
        value=5.0
    )

    volume = st.number_input(
        "Final solution volume (mL)",
        min_value=0.01,
        value=100.0
    )

    if st.button("Calculate Concentration"):

        concentration = (
            weight / volume
        ) * 100

        st.metric(
            "Percentage Concentration",
            f"{concentration:.3f}% w/v"
        )

        st.success(
            f"{weight} g of solute in "
            f"{volume} mL of final solution."
        )

# ==========================================
# MODULE 3: DILUTION CALCULATOR
# ==========================================

elif menu == "Dilution Calculator":

    st.header("💧 Dilution Calculator")

    st.latex("C_1V_1 = C_2V_2")

    c1 = st.number_input(
        "Stock concentration (mg/mL)",
        min_value=0.001,
        value=100.0
    )

    c2 = st.number_input(
        "Required concentration (mg/mL)",
        min_value=0.001,
        value=10.0
    )

    v2 = st.number_input(
        "Required final volume (mL)",
        min_value=0.01,
        value=100.0
    )

    if st.button("Calculate Dilution"):

        if c2 > c1:

            st.error(
                "Required concentration cannot "
                "exceed stock concentration "
                "for simple dilution."
            )

        else:

            v1 = (c2 * v2) / c1

            st.metric(
                "Required Stock Solution",
                f"{v1:.3f} mL"
            )

            st.success(
                f"Measure {v1:.3f} mL of stock "
                f"solution and make up the final "
                f"volume to {v2} mL."
            )

# ==========================================
# MODULE 4: BMI CALCULATOR
# ==========================================

elif menu == "BMI Calculator":

    st.header("⚖ Adult BMI Calculator")

    weight = st.number_input(
        "Body weight (kg)",
        min_value=1.0,
        value=65.0
    )

    height = st.number_input(
        "Height (cm)",
        min_value=1.0,
        value=165.0
    )

    if st.button("Calculate BMI"):

        bmi = weight / ((height / 100) ** 2)

        st.metric(
            "Body Mass Index",
            f"{bmi:.2f} kg/m²"
        )

        if bmi < 18.5:
            category = "Underweight"

        elif bmi < 25:
            category = "Normal weight"

        elif bmi < 30:
            category = "Overweight"

        else:
            category = "Obesity"

        st.info(f"Category: {category}")

        st.caption(
            "Standard adult WHO BMI categories. "
            "Population-specific thresholds may "
            "differ. Not a medical diagnosis."
        )

# ==========================================
# MODULE 5: UV CALIBRATION CURVE
# ==========================================

elif menu == "UV Calibration Curve":

    st.header("📈 UV Calibration Curve Generator")

    st.write(
        "Enter concentration and absorbance values."
    )

    default_data = pd.DataFrame({
        "Concentration (µg/mL)": [
            2, 4, 6, 8, 10
        ],
        "Absorbance": [
            0.12, 0.24, 0.36, 0.48, 0.60
        ]
    })

    data = st.data_editor(
        default_data,
        num_rows="dynamic",
        use_container_width=True
    )

    if st.button("Generate Calibration Curve"):

        data = data.apply(
            pd.to_numeric, errors="coerce"
        ).dropna()

        x = data.iloc[:, 0].to_numpy()
        y = data.iloc[:, 1].to_numpy()

        if len(x) < 2 or len(np.unique(x)) < 2:

            st.error(
                "Enter at least two different "
                "concentration values."
            )

        else:

            slope, intercept = np.polyfit(x, y, 1)

            predicted = slope * x + intercept

            ss_res = np.sum(
                (y - predicted) ** 2
            )

            ss_tot = np.sum(
                (y - np.mean(y)) ** 2
            )

            r2 = (
                1 - ss_res / ss_tot
                if ss_tot > 0 else float("nan")
            )

            x_line = np.linspace(
                min(x), max(x), 100
            )

            fig, ax = plt.subplots(
                figsize=(10, 6)
            )

            ax.scatter(
                x, y,
                color="navy",
                s=80,
                label="Experimental data"
            )

            ax.plot(
                x_line,
                slope * x_line + intercept,
                color="red",
                label="Linear regression"
            )

            ax.set_xlabel(
                "Concentration (µg/mL)"
            )

            ax.set_ylabel("Absorbance")
            ax.set_title("UV Calibration Curve")
            ax.grid(alpha=0.3)
            ax.legend()

            st.pyplot(fig)

            col1, col2, col3 = st.columns(3)

            col1.metric(
                "Slope", f"{slope:.5f}"
            )

            col2.metric(
                "Intercept", f"{intercept:.5f}"
            )

            col3.metric(
                "R²", f"{r2:.5f}"
            )

            st.success(
                f"Regression equation: "
                f"y = {slope:.5f}x "
                f"{intercept:+.5f}"
            )

            download_graph(
                fig, "UV_Calibration_Curve.jpg"
            )

            plt.close(fig)

# ==========================================
# MODULE 6: FTIR SPECTRA GENERATOR
# ==========================================

elif menu == "FTIR Spectra Generator":

    st.header("📊 FTIR Spectra Generator")

    st.warning(
        "This module generates simulated teaching "
        "spectra, not experimental FTIR results."
    )

    drug = st.selectbox(
        "Select a drug",
        [
            "Paracetamol",
            "Aspirin",
            "Ibuprofen",
            "Salicylic Acid"
        ]
    )

    peak_database = {

        "Paracetamol": [
            3325, 3160, 1650,
            1610, 1505, 1250, 835
        ],

        "Aspirin": [
            3000, 1750, 1690,
            1600, 1450, 1200, 750
        ],

        "Ibuprofen": [
            2955, 2860, 1710,
            1505, 1450, 1230, 780
        ],

        "Salicylic Acid": [
            3200, 3000, 1660,
            1600, 1450, 1250, 760
        ]
    }

    if st.button("Generate FTIR Spectrum"):

        x = np.linspace(4000, 400, 5000)

        y = np.full_like(x, 98.0)

        peaks = peak_database[drug]

        for i, peak in enumerate(peaks):

            width = 20 + (i % 3) * 10
            intensity = 25 + (i % 4) * 12

            y -= intensity * np.exp(
                -0.5 * ((x - peak) / width) ** 2
            )

        y = np.clip(y, 0, 100)

        fig, ax = plt.subplots(
            figsize=(12, 6)
        )

        ax.plot(x, y, color="navy")

        for peak in peaks:

            index = np.argmin(
                np.abs(x - peak)
            )

            ax.annotate(
                str(peak),
                (peak, y[index]),
                xytext=(0, -12),
                textcoords="offset points",
                fontsize=8,
                rotation=90
            )

        ax.set_xlim(4000, 400)
        ax.set_ylim(0, 105)

        ax.set_xlabel(
            "Wavenumber (cm⁻¹)"
        )

        ax.set_ylabel(
            "Transmittance (%)"
        )

        ax.set_title(
            f"Simulated FTIR Spectrum of {drug}"
        )

        ax.grid(alpha=0.2)

        st.pyplot(fig)

        st.dataframe(
            pd.DataFrame({
                "Illustrative Peak (cm⁻¹)": peaks
            }),
            use_container_width=True
        )

        download_graph(
            fig, f"{drug}_Simulated_FTIR.jpg"
        )

        plt.close(fig)

# ==========================================
# MODULE 7: DISSOLUTION ANALYZER
# ==========================================

elif menu == "Dissolution Analyzer":

    st.header("💊 Dissolution Profile Analyzer")

    default_data = pd.DataFrame({

        "Time (minutes)": [
            5, 10, 15, 20, 30, 45, 60
        ],

        "Drug Release (%)": [
            15, 30, 45, 60, 75, 90, 98
        ]
    })

    data = st.data_editor(
        default_data,
        num_rows="dynamic",
        use_container_width=True
    )

    if st.button("Generate Dissolution Profile"):

        data = data.apply(
            pd.to_numeric, errors="coerce"
        ).dropna()

        data = data.sort_values(
            "Time (minutes)"
        )

        if data.empty:

            st.error("Enter valid dissolution data.")

        elif (
            (data["Time (minutes)"] < 0).any()
            or (data["Drug Release (%)"] < 0).any()
        ):

            st.error(
                "Time and release values "
                "cannot be negative."
            )

        else:

            fig, ax = plt.subplots(
                figsize=(10, 6)
            )

            ax.plot(
                data["Time (minutes)"],
                data["Drug Release (%)"],
                marker="o",
                linewidth=2.5,
                color="teal"
            )

            ax.set_xlabel("Time (minutes)")
            ax.set_ylabel("Drug Release (%)")
            ax.set_title("Drug Dissolution Profile")

            ax.set_ylim(
                0,
                max(
                    105,
                    data["Drug Release (%)"].max() + 5
                )
            )

            ax.grid(alpha=0.3)

            st.pyplot(fig)

            st.metric(
                "Final Recorded Drug Release",
                f"{data.iloc[-1, 1]:.2f}%"
            )

            download_graph(
                fig, "Dissolution_Profile.jpg"
            )

            plt.close(fig)

# ==========================================
# MODULE 8: ABOUT
# ==========================================

elif menu == "About":

    st.header("About Pharma AI Studio")

    st.markdown("""
    ### Developed by Dr. Anwar Shaikh

    **Pharma AI Studio Version 2.0**

    An integrated software platform for:

    - Pharmaceutical education
    - Pharmaceutical research
    - Analytical chemistry
    - Pharmaceutical calculations
    - Scientific visualization
    - Future AI integration

    **Mission:** Empower pharmacy students,
    teachers and researchers through technology.
    """)

    st.warning(
        "For educational and research purposes. "
        "Not validated for clinical or regulatory use."
    )

# ==========================================
# FOOTER
# ==========================================

st.markdown("""
<div class="footer">
    © 2026 Pharma AI Studio |
    Developed by Dr. Anwar Shaikh
    <br>
    Education • Research • Innovation
</div>
""", unsafe_allow_html=True)