from django.contrib import admin
from .models import Patient, MedicalRecord, Medicine, DiseaseMedicine, Prescription

admin.site.register(Patient)
admin.site.register(MedicalRecord)
admin.site.register(Medicine)
admin.site.register(DiseaseMedicine)
admin.site.register(Prescription)
