from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from reports.analyzer import parse_lab_text
from .models import MedicalRecord
from django.contrib.admin.views.decorators import staff_member_required
from django.http import JsonResponse
from .models import Prescription, MedicalRecord, Medicine

@login_required
def dashboard(request):
    return render(request, 'patients/dashboard.html')

@login_required
def records(request):
    patient = request.user.patient
    records = patient.records.all()
    return render(request, 'patients/records.html', {'records': records})

@login_required
def profile(request):
    patient = request.user.patient
    return render(request, 'patients/profile.html', {'patient': patient})

@staff_member_required
def finalize_prescription(request, record_id):
    record = MedicalRecord.objects.get(id=record_id)
    if request.method == 'POST':
        med_ids = request.POST.getlist('medicines')
        prescription = Prescription.objects.create(record=record, prescribed_by=request.user, finalized=True)
        prescription.medicines.set(Medicine.objects.filter(id__in=med_ids))
        prescription.save()
        return redirect('patient_records')
    meds = Medicine.objects.all()
    return render(request, 'patients/finalize_prescription.html', {'record': record, 'medicines': meds})

@login_required
def upload_report(request):
    if request.method == 'POST' and request.FILES.get('report_file'):
        file = request.FILES['report_file']
        title = request.POST.get('title', 'Untitled')
        patient = request.user.patient

        record = MedicalRecord.objects.create(
            patient=patient,
            title=title,
            file=file
        )

        # Simple parsing
        content = file.read().decode('utf-8', errors='ignore')
        parsed = parse_lab_text(content)
        record.parsed_data = parsed
        record.analyzed_by_ai = True
        record.save()
        return JsonResponse({'status':'success', 'parsed_data': parsed})
    return JsonResponse({'status':'fail'})
