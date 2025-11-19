import os
from django.conf import settings

BASE = settings.BASE_DIR
MODEL_PATH = os.path.join(BASE, 'assistant', 'disease_model.pkl')
VEC_PATH = os.path.join(BASE, 'assistant', 'vectorizer.pkl')
LE_PATH = os.path.join(BASE, 'assistant', 'label_encoder.pkl')

model = None
vectorizer = None
label_encoder = None

if os.path.exists(MODEL_PATH) and os.path.exists(VEC_PATH) and os.path.exists(LE_PATH):
    import pickle
    with open(MODEL_PATH, 'rb') as f:
        model = pickle.load(f)
    with open(VEC_PATH, 'rb') as f:
        vectorizer = pickle.load(f)
    with open(LE_PATH, 'rb') as f:
        label_encoder = pickle.load(f)
else:
    print("⚠️ Model files not found! AI predictor will not work until you add them.")

# Dummy functions so Django doesn’t break
def predict_diseases(symptom_text, top_k=3):
    if model is None:
        return [("dummy_disease", 0.99)]
    # actual code
    X = vectorizer.transform([symptom_text])
    preds = model.predict(X)
    return preds

def suggest_medicines(disease_label, max_items=5):
    from patients.models import Medicine
    return Medicine.objects.all()[:max_items]
