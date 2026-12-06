from models.person import Person
from models.auditable import Auditable


class Patient(Person, Auditable):  # multiple inheritance
    BLOOD_GROUPS = ("A+", "A-", "B+", "B-", "AB+", "AB-", "O+", "O-")  # tuple (immutable)
    total_patients = 0  # class variable

    def __init__(self, name, phone, date_of_birth, national_id, blood_group, patient_id=None):
        super().__init__(name, phone, date_of_birth)
        self.national_id = national_id  # validating setter
        self.blood_group = blood_group  # validating setter
        self.patient_id = patient_id
        self.records = []
        Patient.total_patients += 1

    @property
    def national_id(self):
        """Masked on purpose so the full ID is never displayed (DPG: privacy)."""
        return "*" * (len(self.__national_id) - 3) + self.__national_id[-3:]

    @national_id.setter
    def national_id(self, value):
        if not value or len(value.strip()) < 5:
            raise ValueError("National ID must be at least 5 characters")
        self.__national_id = value.strip()

    @property
    def blood_group(self):
        return self.__blood_group

    @blood_group.setter
    def blood_group(self, value):
        if value not in Patient.BLOOD_GROUPS:
            raise ValueError(f"Blood group must be one of {', '.join(Patient.BLOOD_GROUPS)}")
        self.__blood_group = value

    def get_national_id_for_storage(self):
        """Only the database layer should call this."""
        return self.__national_id

    @classmethod
    def get_total_patients(cls):
        return cls.total_patients

    def get_summary(self):  # overrides the abstract method
        return f"Patient: {self.name} | Blood group: {self.blood_group} | ID: {self.national_id}"
