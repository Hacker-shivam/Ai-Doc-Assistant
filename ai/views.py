from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .predictor import predict_diseases, suggest_medicines
import json

@csrf_exempt
def predict_view(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        symptoms = data.get('symptoms', '')
        preds = predict_diseases(symptoms, top_k=3)
        results = []
        for label, prob in preds:
            meds = suggest_medicines(label)
            meds_serial = [{'id': m.id, 'name': m.name} for m in meds]
            results.append({'disease': label, 'confidence': prob, 'medicines': meds_serial})
        return JsonResponse({'predictions': results})
    return JsonResponse({'error': 'POST only'}, status=400)
