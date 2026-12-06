from datetime import date


class MedicalRecord:
    def __init__(self, patient, diagnosis, treatment, record_id=None, date_created=None):
        self.patient = patient
        self.diagnosis = diagnosis    # validating setters
        self.treatment = treatment
        self.record_id = record_id
        self.date_created = date_created or date.today()

    @property
    def diagnosis(self):
        return self.__diagnosis

    @diagnosis.setter
    def diagnosis(self, value):
        if not value or not value.strip():
            raise ValueError("Diagnosis cannot be empty")
        self.__diagnosis = value.strip()

    @property
    def treatment(self):
        return self.__treatment

    @treatment.setter
    def treatment(self, value):
        if not value or not value.strip():
            raise ValueError("Treatment cannot be empty")
        self.__treatment = value.strip()

    def __str__(self):
        return f"{self.date_created} | {self.patient.name} | {self.diagnosis}"
