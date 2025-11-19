import os
import joblib
from django.shortcuts import render
from django.http import JsonResponse

# ----------------------------
# MODEL PATHS
# ----------------------------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))        # assistant/
MODEL_DIR = os.path.dirname(BASE_DIR)                        # project/

disease_model_path = os.path.join(MODEL_DIR, "disease_model.pkl")
vectorizer_path = os.path.join(MODEL_DIR, "vectorizer.pkl")
label_encoder_path = os.path.join(MODEL_DIR, "label_encoder.pkl")

# ----------------------------
# LOAD MODELS
# ----------------------------
try:
    disease_model = joblib.load(disease_model_path)
    vectorizer = joblib.load(vectorizer_path)
    label_encoder = joblib.load(label_encoder_path)
    print("✅ Models Loaded Successfully")
except Exception as e:
    print("❌ ERROR LOADING MODELS:", e)
    disease_model = None
    vectorizer = None
    label_encoder = None

# ----------------------------
# SYMPTOM LIST (use dropdown)
# ----------------------------
SYMPTOM_LIST = [
    "fever", "cough", "cold", "headache", "nausea", "vomiting", "fatigue",
    "body pain", "sore throat", "breathing difficulty", "chest pain",
    "runny nose", "diarrhea", "dizziness", "rash", "anxiety",
    "itching", "eye redness", "loss of appetite"
]


# ----------------------------
# HOME PAGE
# ----------------------------
def home(request):
    return render(request, "assistant/index.html", {"symptoms": SYMPTOM_LIST})


# ----------------------------
# PREDICT DISEASE
# ----------------------------
def predict_disease(request):
    if request.method == "POST":

        s1 = request.POST.get("symptom1", "")
        s2 = request.POST.get("symptom2", "")
        s3 = request.POST.get("symptom3", "")

        symptoms_text = " ".join([s1, s2, s3]).strip()

        if symptoms_text == "":
            return render(request, "assistant/index.html", {
                "error": "⚠ Please select at least one symptom.",
                "symptoms": SYMPTOM_LIST
            })

        if disease_model is None:
            return render(request, "assistant/index.html", {
                "error": "❌ Model not loaded. Check .pkl file paths.",
                "symptoms": SYMPTOM_LIST
            })

        # vectorize
        symptoms_vector = vectorizer.transform([symptoms_text])

        # predict
        prediction = disease_model.predict(symptoms_vector)[0]

        # decode
        disease_name = label_encoder.inverse_transform([prediction])[0]

        context = {
            "symptoms_entered": symptoms_text,
            "predicted_disease": disease_name,
        }

        return render(request, "assistant/result.html", context)

    return render(request, "assistant/index.html", {"symptoms": SYMPTOM_LIST})


# ----------------------------
# API (AJAX)
# ----------------------------
def api_predict(request):
    symptoms = request.GET.get("symptoms", "")

    if symptoms == "":
        return JsonResponse({"error": "Symptoms required"}, status=400)

    vector = vectorizer.transform([symptoms])
    pred = disease_model.predict(vector)[0]
    disease = label_encoder.inverse_transform([pred])[0]

    return JsonResponse({"disease": disease})
