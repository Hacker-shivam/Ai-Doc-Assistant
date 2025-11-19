from django.db import models
from django.contrib.auth.models import User

class Patient(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    phone = models.CharField(max_length=20, blank=True, null=True)
    dob = models.DateField(blank=True, null=True)
    gender = models.CharField(max_length=10, blank=True, null=True)
    address = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.user.get_full_name() or self.user.username

class MedicalRecord(models.Model):
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE, related_name='records')
    title = models.CharField(max_length=200)
    uploaded_at = models.DateTimeField(auto_now_add=True)
    notes = models.TextField(blank=True)
    file = models.FileField(upload_to='medical_reports/', blank=True, null=True)
    parsed_data = models.JSONField(blank=True, null=True)
    analyzed_by_ai = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.patient} - {self.title} ({self.uploaded_at.date()})"

class Medicine(models.Model):
    name = models.CharField(max_length=200)
    generic = models.CharField(max_length=200, blank=True, null=True)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name

class DiseaseMedicine(models.Model):
    disease_label = models.CharField(max_length=200)
    medicine = models.ForeignKey(Medicine, on_delete=models.CASCADE)
    priority = models.IntegerField(default=0)
    notes = models.TextField(blank=True, null=True)

class Prescription(models.Model):
    record = models.ForeignKey(MedicalRecord, on_delete=models.CASCADE, related_name='prescriptions')
    prescribed_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    medicines = models.ManyToManyField(Medicine)
    finalized = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    notes = models.TextField(blank=True, null=True)
