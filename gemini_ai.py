import google.generativeai as genai

# Configure API key
genai.configure(api_key="AIzaSyBBsbTKBWEqh_v6QIeyPSW800ZlaJYniCQ")

def get_available_model():
    """
    Pick the first available text-capable model.
    This avoids version/model mismatch errors.
    """
    for m in genai.list_models():
        if "generateContent" in m.supported_generation_methods:
            return m.name
    return None

MODEL_NAME = get_available_model()

def get_ai_prediction(crop, place, date):
    # 🚨 Safety fallback if no model is found
    if MODEL_NAME is None:
        return (
            "Status: Stable\n"
            "Alert Color: Yellow\n"
            "Expected Price Range (₹): 1200–1500\n"
            "Advice for Farmer: AI model temporarily unavailable. Please check later."
        )

    model = genai.GenerativeModel(MODEL_NAME)

    prompt = f"""
You are an agricultural market expert.

Predict surplus or deficit for:
Crop: {crop}
Location: {place}
Date: {date}
Radius: 50 km

Respond strictly in this format:
Status: Surplus / Deficit / Stable
Alert Color: Red / Yellow / Green
Expected Price Range (₹)
Advice for Farmer (1–2 lines)
"""

    response = model.generate_content(prompt)
    return response.text                                                                                                                                    










