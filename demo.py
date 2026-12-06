"""Console demo of the OOP concepts. Runs WITHOUT PostgreSQL (in-memory only)."""
from models.doctor import Doctor
from models.manager import RecordManager
from models.patient import Patient
from models.person import Person

m = RecordManager()  # no database

print("--- Create objects ---")
p1 = m.add_patient(Patient("Aminata Kamara", "076123456", "2001-05-14", "SL123456", "O+"))
p2 = m.add_patient(Patient("Mohamed Bangura", "077987654", "1995-09-30", "SL654321", "A+"))
d1 = m.add_doctor(Doctor("Sesay", "078555111", "1980-03-02", "General Medicine", "MD-2041"))
a1 = m.add_appointment(p1.patient_id, d1.doctor_id, "2026-11-20")
r1 = m.add_record(p1.patient_id, "Malaria", "Artemether-lumefantrine")

print("\n--- Polymorphism: same method, different output ---")
for person in (p1, p2, d1):
    print(person.get_summary())

print("\n--- Display (data structures) ---")
m.display_patients(); m.display_doctors(); m.display_appointments(); m.display_records()

print("\n--- Update and delete ---")
m.update_patient(p2.patient_id, phone="077000000")
m.update_appointment_status(a1.appointment_id, "Completed")
m.delete_patient(p2.patient_id)
m.display_patients(); m.display_appointments()

print("\n--- Class method and encapsulation ---")
print("Total patients created:", Patient.get_total_patients())
print("Masked ID:", p1.national_id)
try:
    p1.national_id = "12"
except ValueError as e:
    print("Validation works:", e)

print("\n--- Abstract class cannot be instantiated ---")
try:
    Person("X", "1", "2000-01-01")
except TypeError as e:
    print("TypeError:", e)

print("\n--- Audit log (mixin / multiple inheritance) ---")
print(p1.get_audit_log())
