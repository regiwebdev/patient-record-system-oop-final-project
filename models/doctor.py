from models.person import Person
from models.auditable import Auditable


class Doctor(Person, Auditable):
    def __init__(self, name, phone, date_of_birth, specialization, license_no, doctor_id=None):
        super().__init__(name, phone, date_of_birth)
        self.specialization = specialization  # validating setters
        self.license_no = license_no
        self.doctor_id = doctor_id
        self.patients = []

    @property
    def specialization(self):
        return self.__specialization

    @specialization.setter
    def specialization(self, value):
        if not value or not value.strip():
            raise ValueError("Specialization cannot be empty")
        self.__specialization = value.strip()

    @property
    def license_no(self):
        return self.__license_no

    @license_no.setter
    def license_no(self, value):
        if not value or not value.strip():
            raise ValueError("Licence number cannot be empty")
        self.__license_no = value.strip()

    def add_patient(self, patient):
        if patient not in self.patients:
            self.patients.append(patient)

    def get_summary(self):  # same method, different output
        return f"Dr. {self.name} | {self.specialization} | Patients: {len(self.patients)}"
