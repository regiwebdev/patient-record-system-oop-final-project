import os

import psycopg2


class Database:
    """All PostgreSQL access lives here."""

    def __init__(self, host="localhost", port="5432", dbname="patient_records",
                 user="postgres", password=""):
        self.conn = psycopg2.connect(host=host, port=port, dbname=dbname,
                                     user=user, password=password)

    def _run(self, sql, params=(), fetch=None):
        # "with self.conn" commits on success and rolls back on error
        with self.conn:
            with self.conn.cursor() as cur:
                cur.execute(sql, params)
                if fetch == "one":
                    return cur.fetchone()
                if fetch == "all":
                    return cur.fetchall()

    def init_schema(self):
        path = os.path.join(os.path.dirname(__file__), "schema.sql")
        with open(path, encoding="utf-8") as f:
            self._run(f.read())

    # ---------- patients ----------
    def insert_patient(self, p):
        return self._run(
            "INSERT INTO patients (name, phone, date_of_birth, national_id, blood_group) "
            "VALUES (%s, %s, %s, %s, %s) RETURNING id",
            (p.name, p.phone, p.date_of_birth, p.get_national_id_for_storage(), p.blood_group),
            "one")[0]

    def update_patient(self, p):
        self._run(
            "UPDATE patients SET name=%s, phone=%s, date_of_birth=%s, national_id=%s, "
            "blood_group=%s WHERE id=%s",
            (p.name, p.phone, p.date_of_birth, p.get_national_id_for_storage(),
             p.blood_group, p.patient_id))

    def delete_patient(self, patient_id):
        self._run("DELETE FROM patients WHERE id=%s", (patient_id,))

    def fetch_patients(self):
        return self._run("SELECT id, name, phone, date_of_birth, national_id, blood_group "
                         "FROM patients ORDER BY id", fetch="all")

    # ---------- doctors ----------
    def insert_doctor(self, d):
        return self._run(
            "INSERT INTO doctors (name, phone, date_of_birth, specialization, license_no) "
            "VALUES (%s, %s, %s, %s, %s) RETURNING id",
            (d.name, d.phone, d.date_of_birth, d.specialization, d.license_no), "one")[0]

    def update_doctor(self, d):
        self._run(
            "UPDATE doctors SET name=%s, phone=%s, date_of_birth=%s, specialization=%s, "
            "license_no=%s WHERE id=%s",
            (d.name, d.phone, d.date_of_birth, d.specialization, d.license_no, d.doctor_id))

    def delete_doctor(self, doctor_id):
        self._run("DELETE FROM doctors WHERE id=%s", (doctor_id,))

    def fetch_doctors(self):
        return self._run("SELECT id, name, phone, date_of_birth, specialization, license_no "
                         "FROM doctors ORDER BY id", fetch="all")

    # ---------- appointments ----------
    def insert_appointment(self, a):
        return self._run(
            "INSERT INTO appointments (patient_id, doctor_id, appointment_date, status) "
            "VALUES (%s, %s, %s, %s) RETURNING id",
            (a.patient.patient_id, a.doctor.doctor_id, a.appointment_date, a.status),
            "one")[0]

    def update_appointment_status(self, appointment_id, status):
        self._run("UPDATE appointments SET status=%s WHERE id=%s", (status, appointment_id))

    def delete_appointment(self, appointment_id):
        self._run("DELETE FROM appointments WHERE id=%s", (appointment_id,))

    def fetch_appointments(self):
        return self._run("SELECT id, patient_id, doctor_id, appointment_date, status "
                         "FROM appointments ORDER BY id", fetch="all")

    # ---------- medical records ----------
    def insert_record(self, r):
        return self._run(
            "INSERT INTO medical_records (patient_id, diagnosis, treatment, date_created) "
            "VALUES (%s, %s, %s, %s) RETURNING id",
            (r.patient.patient_id, r.diagnosis, r.treatment, r.date_created), "one")[0]

    def update_record(self, record_id, diagnosis, treatment):
        self._run("UPDATE medical_records SET diagnosis=%s, treatment=%s WHERE id=%s",
                  (diagnosis, treatment, record_id))

    def delete_record(self, record_id):
        self._run("DELETE FROM medical_records WHERE id=%s", (record_id,))

    def fetch_records(self):
        return self._run("SELECT id, patient_id, diagnosis, treatment, date_created "
                         "FROM medical_records ORDER BY id", fetch="all")
