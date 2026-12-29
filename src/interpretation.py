def interpret_ph(ph):
    if ph < 4.5:
        return "Strongly acidic"
    elif ph <= 5.5:
        return "Moderately acidic"
    elif ph <= 6.5:
        return "Slightly acidic"
    elif ph <= 7.5:
        return "Neutral"
    elif ph <= 8.5:
        return "Slightly alkaline"
    elif ph <= 9.5:
        return "Moderately alkaline"
    else:
        return "Strongly alkaline"


def interpret_ec(ec):
    if ec <= 0.4:
        return "Normal / Non-saline"
    elif ec <= 0.8:
        return "Very slightly saline"
    elif ec <= 1.6:
        return "Moderately saline"
    else:
        return "Strongly saline"


def interpret_oc(oc):
    if oc < 0.5:
        return "Low"
    elif oc <= 0.75:
        return "Medium"
    else:
        return "High"


def interpret_s(s):
    if s < 10:
        return "Deficient"
    else:
        return "Sufficient"


def interpret_zn(zn):
    if zn < 0.6:
        return "Deficient"
    else:
        return "Sufficient"


def interpret_fe(fe):
    if fe < 4.5:
        return "Deficient"
    else:
        return "Sufficient"


def interpret_cu(cu):
    if cu < 0.2:
        return "Deficient"
    else:
        return "Sufficient"


def interpret_mn(mn):
    if mn < 2.0:
        return "Deficient"
    else:
        return "Sufficient"


def interpret_b(b):
    if b < 0.5:
        return "Deficient"
    else:
        return "Sufficient"

def interpret_soil(soil_data):
    return {
        "pH": interpret_ph(soil_data["ph"]),
        "EC": interpret_ec(soil_data["ec"]),
        "OC": interpret_oc(soil_data["oc"]),
        "S": interpret_s(soil_data["S"]),
        "Zn": interpret_zn(soil_data["zn"]),
        "Fe": interpret_fe(soil_data["fe"]),
        "Cu": interpret_cu(soil_data["cu"]),
        "Mn": interpret_mn(soil_data["Mn"]),
        "B": interpret_b(soil_data["B"])
    }



