import joblib

from src.interpretation import interpret_soil
from src.recommendations import generate_recommendations


# Load trained model
model = joblib.load("models/balanced_random_forest.pkl")

# Load feature names used during training
feature_names = joblib.load("models/feature_names.pkl")


# Fertility class labels
fertility_labels = {
    0: "Less Fertile",
    1: "Fertile",
    2: "Highly Fertile"
}


def analyze_soil(soil_data):

    # 1. Interpret soil parameters
    interpretation = interpret_soil(soil_data)

    # 2. Prepare input for ML model
    sample_features = soil_data[feature_names].to_frame().T

    # 3. Predict fertility class
    prediction = model.predict(sample_features)

    predicted_class = int(prediction[0])
    predicted_label = fertility_labels[predicted_class]

    # 4. Get probability estimates
    probabilities = model.predict_proba(sample_features)[0]

    probability_dict = {
        "Less Fertile": probabilities[0],
        "Fertile": probabilities[1],
        "Highly Fertile": probabilities[2]
    }

    # 5. Generate management suggestions
    recommendations = generate_recommendations(interpretation)

    # 6. Return complete analysis
    return {
        "fertility_prediction": predicted_label,
        "interpretation": interpretation,
        "probabilities": probability_dict,
        "recommendations": recommendations
    }
    st.warning(
        "⚠️ This application provides general soil interpretation "
        "and management suggestions based on the entered soil-test "
        "values. It does not replace laboratory testing or advice "
        "from qualified agricultural professionals."
    )