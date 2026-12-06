from models.appointment import Appointment
from models.doctor import Doctor
from models.medical_record import MedicalRecord
from models.patient import Patient


class RecordManager:
    """Holds all objects in memory (dicts) and keeps PostgreSQL in sync (if a db is given)."""

    PATIENT_FIELDS = ("name", "phone", "date_of_birth", "national_id", "blood_group")
    DOCTOR_FIELDS = ("name", "phone", "date_of_birth", "specialization", "license_no")

    def __init__(self, db=None):
        self.db = db
        self.patients = {}      # id -> Patient
        self.doctors = {}       # id -> Doctor
        self.appointments = {}  # id -> Appointment
        self.records = {}       # id -> MedicalRecord

    # ---------- helpers ----------
    @staticmethod
    def _next_id(store):
        return max(store, default=0) + 1

    def get_patient(self, patient_id):
        if patient_id not in self.patients:
            raise KeyError(f"Patient {patient_id} not found")
        return self.patients[patient_id]

    def get_doctor(self, doctor_id):
        if doctor_id not in self.doctors:
            raise KeyError(f"Doctor {doctor_id} not found")
        return self.doctors[doctor_id]

    # ---------- patients ----------
    def add_patient(self, patient):
        patient.patient_id = (self.db.insert_patient(patient) if self.db
                              else self._next_id(self.patients))
        self.patients[patient.patient_id] = patient
        patient.log_action("Patient created")
        return patient

    def update_patient(self, patient_id, **fields):
        p = self.get_patient(patient_id)
        for key, value in fields.items():
            if key not in self.PATIENT_FIELDS:
                raise ValueError(f"Cannot update field '{key}'")
            setattr(p, key, value)
        if self.db:
            self.db.update_patient(p)
        p.log_action("Patient updated")
        return p

    def delete_patient(self, patient_id):
        p = self.get_patient(patient_id)
        if self.db:
            self.db.delete_patient(patient_id)  # cascades in the database
        del self.patients[patient_id]
        self.appointments = {k: a for k, a in self.appointments.items() if a.patient is not p}
        self.records = {k: r for k, r in self.records.items() if r.patient is not p}
        for d in self.doctors.values():
            if p in d.patients:
                d.patients.remove(p)

    def display_patients(self):
        for p in self.patients.values():
            print(f"[{p.patient_id}] {p}")

    # ---------- doctors ----------
    def add_doctor(self, doctor):
        doctor.doctor_id = (self.db.insert_doctor(doctor) if self.db
                            else self._next_id(self.doctors))
        self.doctors[doctor.doctor_id] = doctor
        doctor.log_action("Doctor created")
        return doctor

    def update_doctor(self, doctor_id, **fields):
        d = self.get_doctor(doctor_id)
        for key, value in fields.items():
            if key not in self.DOCTOR_FIELDS:
                raise ValueError(f"Cannot update field '{key}'")
            setattr(d, key, value)
        if self.db:
            self.db.update_doctor(d)
        d.log_action("Doctor updated")
        return d

    def delete_doctor(self, doctor_id):
        d = self.get_doctor(doctor_id)
        if self.db:
            self.db.delete_doctor(doctor_id)
        del self.doctors[doctor_id]
        self.appointments = {k: a for k, a in self.appointments.items() if a.doctor is not d}

    def display_doctors(self):
        for d in self.doctors.values():
            print(f"[{d.doctor_id}] {d}")

    # ---------- appointments ----------
    def add_appointment(self, patient_id, doctor_id, date_string, status="Scheduled"):
        patient, doctor = self.get_patient(patient_id), self.get_doctor(doctor_id)
        appt = Appointment.from_string(patient, doctor, date_string, status)
        appt.appointment_id = (self.db.insert_appointment(appt) if self.db
                               else self._next_id(self.appointments))
        self.appointments[appt.appointment_id] = appt
        doctor.add_patient(patient)
        return appt

    def update_appointment_status(self, appointment_id, status):
        if not Appointment.is_valid_status(status):
            raise ValueError(f"Status must be one of {Appointment.VALID_STATUSES}")
        appt = self.appointments[appointment_id]
        appt.status = status
        if self.db:
            self.db.update_appointment_status(appointment_id, status)
        return appt

    def delete_appointment(self, appointment_id):
        if self.db:
            self.db.delete_appointment(appointment_id)
        del self.appointments[appointment_id]

    def display_appointments(self):
        for a in self.appointments.values():
            print(f"[{a.appointment_id}] {a}")

    # ---------- medical records ----------
    def add_record(self, patient_id, diagnosis, treatment):
        patient = self.get_patient(patient_id)
        rec = MedicalRecord(patient, diagnosis, treatment)
        rec.record_id = (self.db.insert_record(rec) if self.db
                         else self._next_id(self.records))
        self.records[rec.record_id] = rec
        patient.records.append(rec)
        return rec

    def update_record(self, record_id, diagnosis, treatment):
        rec = self.records[record_id]
        rec.diagnosis = diagnosis
        rec.treatment = treatment
        if self.db:
            self.db.update_record(record_id, rec.diagnosis, rec.treatment)
        return rec

    def delete_record(self, record_id):
        rec = self.records[record_id]
        if self.db:
            self.db.delete_record(record_id)
        rec.patient.records.remove(rec)
        del self.records[record_id]

    def display_records(self):
        for r in self.records.values():
            print(f"[{r.record_id}] {r}")

    # ---------- database loading ----------
    def load_from_db(self):
        self.patients, self.doctors = {}, {}
        self.appointments, self.records = {}, {}
        Patient.total_patients = 0
        for (i, name, phone, dob, nid, bg) in self.db.fetch_patients():
            self.patients[i] = Patient(name, phone, str(dob), nid, bg, patient_id=i)
        for (i, name, phone, dob, spec, lic) in self.db.fetch_doctors():
            self.doctors[i] = Doctor(name, phone, str(dob), spec, lic, doctor_id=i)
        for (i, pid, did, adate, status) in self.db.fetch_appointments():
            patient, doctor = self.patients[pid], self.doctors[did]
            self.appointments[i] = Appointment(patient, doctor, adate, status, i)
            doctor.add_patient(patient)
        for (i, pid, diagnosis, treatment, created) in self.db.fetch_records():
            rec = MedicalRecord(self.patients[pid], diagnosis, treatment, i, created)
            self.records[i] = rec
            self.patients[pid].records.append(rec)

    def reload(self):
        if self.db:
            self.load_from_db()
