
import streamlit as st
import pandas as pd

from src.analyze import analyze_soil


# Page configuration
st.set_page_config(
    page_title="Soil Quality Analyzer",
    page_icon="🌱",
    layout="wide"
)


# Title
st.title("🌱 Soil Quality Analyzer")

st.write(
    "Analyze soil-test data to understand soil fertility, "
    "soil parameter conditions, and management suggestions."
)

st.info(
    "This application analyzes soil-test values provided by the user. "
    "It does not directly measure soil nutrients."
)


# Input method
st.subheader("Choose Input Method")

input_method = st.radio(
    "How would you like to provide the soil data?",
    ["Enter Values Manually", "Upload Soil Report"]
)


# ============================================================
# MANUAL INPUT
# ============================================================

if input_method == "Enter Values Manually":

    st.subheader("📝 Enter Soil Test Values")

    st.write(
        "Enter the values from your soil test report."
    )

    col1, col2, col3 = st.columns(3)

    with col1:

        N = st.number_input(
            "Nitrogen (N)",
            min_value=0.0
        )

        P = st.number_input(
            "Phosphorus (P)",
            min_value=0.0
        )

        K = st.number_input(
            "Potassium (K)",
            min_value=0.0
        )

        ph = st.number_input(
            "pH",
            min_value=0.0,
            max_value=14.0
        )

    with col2:

        ec = st.number_input(
            "Electrical Conductivity (EC)",
            min_value=0.0
        )

        oc = st.number_input(
            "Organic Carbon (OC)",
            min_value=0.0
        )

        S = st.number_input(
            "Sulphur (S)",
            min_value=0.0
        )

        zn = st.number_input(
            "Zinc (Zn)",
            min_value=0.0
        )

    with col3:

        fe = st.number_input(
            "Iron (Fe)",
            min_value=0.0
        )

        cu = st.number_input(
            "Copper (Cu)",
            min_value=0.0
        )

        Mn = st.number_input(
            "Manganese (Mn)",
            min_value=0.0
        )

        B = st.number_input(
            "Boron (B)",
            min_value=0.0
        )

    analyze_button = st.button(
        "🔍 Analyze Soil",
        type="primary"
    )

    # ========================================================
    # SOIL ANALYSIS
    # ========================================================

    if analyze_button:

        soil_data = pd.Series({
            "N": N,
            "P": P,
            "K": K,
            "ph": ph,
            "ec": ec,
            "oc": oc,
            "S": S,
            "zn": zn,
            "fe": fe,
            "cu": cu,
            "Mn": Mn,
            "B": B
        })

        result = analyze_soil(soil_data)

        st.success(
            "Soil analysis completed successfully!"
        )

        # ----------------------------------------------------
        # Fertility Prediction
        # ----------------------------------------------------

        st.subheader("🌱 Fertility Prediction")

        st.write(
            f"### {result['fertility_prediction']}"
        )

        # ----------------------------------------------------
        # Fertility Probabilities
        # ----------------------------------------------------

        st.subheader("📊 Fertility Probabilities")

        probabilities = result["probabilities"]

        probability_df = pd.DataFrame({
            "Fertility Level": probabilities.keys(),
            "Probability": probabilities.values()
        })

        probability_df["Probability"] = (
            probability_df["Probability"] * 100
        ).round(2)

        st.bar_chart(
            probability_df.set_index(
                "Fertility Level"
            )
        )

        st.dataframe(
            probability_df,
            use_container_width=True,
            hide_index=True
        )

        # ----------------------------------------------------
        # Soil Parameter Interpretation
        # ----------------------------------------------------

        st.subheader(
            "🧪 Soil Parameter Interpretation"
        )

        interpretation = result["interpretation"]

        interpretation_df = pd.DataFrame({
            "Parameter": interpretation.keys(),
            "Status": interpretation.values()
        })

        st.dataframe(
            interpretation_df,
            use_container_width=True,
            hide_index=True
        )

        # ----------------------------------------------------
        # Management Suggestions
        # ----------------------------------------------------

        st.subheader(
            "🌾 Management Suggestions"
        )

        recommendations = result["recommendations"]

        for recommendation in recommendations:

            st.info(
                f"💡 {recommendation}"
            )

        # ----------------------------------------------------
        # Disclaimer
        # ----------------------------------------------------

        st.warning(
            "⚠️ This application provides general soil interpretation "
            "and management suggestions based on the entered soil-test "
            "values. It does not replace laboratory testing or advice "
            "from qualified agricultural professionals."
        )


# ============================================================
# UPLOAD SOIL REPORT
# ============================================================

elif input_method == "Upload Soil Report":

    st.subheader("📂 Upload Soil Report")

    st.write(
        "Upload a soil report in CSV or Excel format. "
        "The file should contain one soil sample."
    )

    uploaded_file = st.file_uploader(
        "Choose a soil report file",
        type=["csv", "xlsx"]
    )

    if uploaded_file is not None:

        # ----------------------------------------------------
        # Read uploaded file
        # ----------------------------------------------------

        if uploaded_file.name.lower().endswith(".csv"):

            uploaded_data = pd.read_csv(
                uploaded_file
            )

        elif uploaded_file.name.lower().endswith(".xlsx"):

            uploaded_data = pd.read_excel(
                uploaded_file
            )

        else:

            st.error(
                "Unsupported file format."
            )

            st.stop()

        st.success(
            "Soil report uploaded successfully!"
        )

        # ----------------------------------------------------
        # Required soil parameters
        # ----------------------------------------------------

        required_features = [
            "N",
            "P",
            "K",
            "ph",
            "ec",
            "oc",
            "S",
            "zn",
            "fe",
            "cu",
            "Mn",
            "B"
        ]

        # ----------------------------------------------------
        # Check required columns
        # ----------------------------------------------------

        missing_features = [
            feature
            for feature in required_features
            if feature not in uploaded_data.columns
        ]

        if missing_features:

            st.error(
                "The uploaded file is missing these required "
                f"columns: {missing_features}"
            )

        elif len(uploaded_data) == 0:

            st.error(
                "The uploaded soil report is empty."
            )

        elif len(uploaded_data) > 1:

            st.warning(
                "Please upload a soil report containing "
                "only one soil sample."
            )

        else:

            # ------------------------------------------------
            # Get the single soil sample
            # ------------------------------------------------

            soil_values = uploaded_data[
                required_features
            ].iloc[0]

            # ------------------------------------------------
            # Check for missing values
            # ------------------------------------------------

            if soil_values.isnull().any():

                missing_values = soil_values[
                    soil_values.isnull()
                ].index.tolist()

                st.error(
                    "The soil report contains missing values for: "
                    f"{missing_values}"
                )

            else:

                # --------------------------------------------
                # Check numeric values
                # --------------------------------------------

                numeric_values = pd.to_numeric(
                    soil_values,
                    errors="coerce"
                )

                if numeric_values.isnull().any():

                    invalid_values = numeric_values[
                        numeric_values.isnull()
                    ].index.tolist()

                    st.error(
                        "These soil parameters contain invalid "
                        f"non-numeric values: {invalid_values}"
                    )

                else:

                    st.success(
                        "All required soil parameters are present "
                        "and valid."
                    )

                    # ----------------------------------------
                    # Display uploaded soil values
                    # ----------------------------------------

                    st.subheader(
                        "📋 Soil Test Values"
                    )

                    soil_values_df = pd.DataFrame({
                        "Parameter": required_features,
                        "Value": numeric_values.values
                    })

                    st.dataframe(
                        soil_values_df,
                        use_container_width=True,
                        hide_index=True
                    )

                    # ----------------------------------------
                    # Analyze soil
                    # ----------------------------------------

                    analyze_uploaded_button = st.button(
                        "🔍 Analyze Soil",
                        type="primary"
                    )

                    if analyze_uploaded_button:

                        soil_data = numeric_values

                        result = analyze_soil(
                            soil_data
                        )

                        st.success(
                            "Soil analysis completed successfully!"
                        )

                        # ------------------------------------
                        # Fertility Prediction
                        # ------------------------------------

                        st.subheader(
                            "🌱 Fertility Prediction"
                        )

                        st.write(
                            f"### "
                            f"{result['fertility_prediction']}"
                        )

                        # ------------------------------------
                        # Fertility Probabilities
                        # ------------------------------------

                        st.subheader(
                            "📊 Fertility Probabilities"
                        )

                        probabilities = result[
                            "probabilities"
                        ]

                        probability_df = pd.DataFrame({
                            "Fertility Level":
                                probabilities.keys(),

                            "Probability":
                                probabilities.values()
                        })

                        probability_df[
                            "Probability"
                        ] = (
                            probability_df[
                                "Probability"
                            ] * 100
                        ).round(2)

                        st.bar_chart(
                            probability_df.set_index(
                                "Fertility Level"
                            )
                        )

                        st.dataframe(
                            probability_df,
                            use_container_width=True,
                            hide_index=True
                        )

                        # ------------------------------------
                        # Soil Parameter Interpretation
                        # ------------------------------------

                        st.subheader(
                            "🧪 Soil Parameter Interpretation"
                        )

                        interpretation = result[
                            "interpretation"
                        ]

                        interpretation_df = pd.DataFrame({
                            "Parameter":
                                interpretation.keys(),

                            "Status":
                                interpretation.values()
                        })

                        st.dataframe(
                            interpretation_df,
                            use_container_width=True,
                            hide_index=True
                        )

                        # ------------------------------------
                        # Management Suggestions
                        # ------------------------------------

                        st.subheader(
                            "🌾 Management Suggestions"
                        )

                        recommendations = result[
                            "recommendations"
                        ]

                        for recommendation in recommendations:

                            st.info(
                                f"💡 {recommendation}"
                            )

                        # ------------------------------------
                        # Disclaimer
                        # ------------------------------------

                        st.warning(
                            "⚠️ This application provides general "
                            "soil interpretation and management "
                            "suggestions based on the uploaded "
                            "soil-test values. It does not replace "
                            "laboratory testing or advice from "
                            "qualified agricultural professionals."
                        )