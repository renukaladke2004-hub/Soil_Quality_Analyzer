def generate_recommendations(interpretation):
    recommendations = []

    # pH management
    if interpretation["pH"] in [
        "Strongly acidic",
        "Moderately acidic",
        "Slightly acidic"
    ]:
        recommendations.append(
            "Soil is acidic. Consider suitable pH management based on "
            "crop requirements and professional soil-test recommendations."
        )

    elif interpretation["pH"] in [
        "Slightly alkaline",
        "Moderately alkaline",
        "Strongly alkaline"
    ]:
        recommendations.append(
            "Soil is alkaline. Consider suitable pH management based on "
            "crop requirements and professional soil-test recommendations."
        )

    # Salinity
    if interpretation["EC"] in [
        "Very slightly saline",
        "Moderately saline",
        "Strongly saline"
    ]:
        recommendations.append(
            "Soil shows some degree of salinity. Monitor soil salinity "
            "and maintain suitable irrigation and drainage practices."
        )

    # Organic Carbon
    if interpretation["OC"] == "Low":
        recommendations.append(
            "Organic carbon is low. Consider practices that improve "
            "soil organic matter, such as suitable organic residues "
            "or organic amendments."
        )

    # Sulphur
    if interpretation["S"] == "Deficient":
        recommendations.append(
            "Sulphur is deficient. Consider a suitable sulphur source "
            "based on crop requirements and soil-test recommendations."
        )

    # Zinc
    if interpretation["Zn"] == "Deficient":
        recommendations.append(
            "Zinc is deficient. Consider a suitable zinc source and "
            "follow crop-specific recommendations for the application rate."
        )

    # Iron
    if interpretation["Fe"] == "Deficient":
        recommendations.append(
            "Iron is deficient. Consider suitable iron management "
            "based on crop requirements and soil-test recommendations."
        )

    # Copper
    if interpretation["Cu"] == "Deficient":
        recommendations.append(
            "Copper is deficient. Consider suitable copper management "
            "based on crop requirements and soil-test recommendations."
        )

    # Manganese
    if interpretation["Mn"] == "Deficient":
        recommendations.append(
            "Manganese is deficient. Consider suitable manganese management "
            "based on crop requirements and soil-test recommendations."
        )

    # Boron
    if interpretation["B"] == "Deficient":
        recommendations.append(
            "Boron is deficient. Consider a suitable boron source based "
            "on crop requirements. Avoid excessive application."
        )

    # No issues
    if not recommendations:
        recommendations.append(
            "No parameter-specific management suggestion was triggered "
            "by the selected interpretation criteria."
        )

    return recommendations