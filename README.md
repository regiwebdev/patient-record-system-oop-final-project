# Patient Record System

PROG211 Object-Oriented Programming 1, Group Project (Limkokwing University, Sierra Leone).
A Python OOP application with a PostgreSQL database and a PyQt6 interface for managing
patients, doctors, appointments and medical records.

**Group members:** [Reginald Obededom Alex Michael Johnson - 905006260], [Sidi Mohamed Saccoh - 905005747], [Emmanuel Meemore Jones - 905006350], [Alhaji Dauda Kamara - 905006362], [Nathaniel Ernest Awoonor Renner - 905005845]

## Features
- Add, update, delete and search patients, doctors, appointments and medical records
- Appointments and medical records are linked to real patients and doctors (drop-down lists)
- Input is validated in the model classes (phone, dates, blood group, required fields)
- National IDs are masked on screen (for example `*****456`)
- All data is stored in PostgreSQL; the tables are created automatically on first connection
- Console demo of the OOP concepts that needs no database

## OOP concepts and where to find them

| Concept | Where |
|---|---|
| Classes and objects | `models/`: Patient, Doctor, Appointment, MedicalRecord, RecordManager |
| Instance methods | `RecordManager.add_patient()`, `Doctor.add_patient()`, `Appointment.complete()` |
| Class methods | `Patient.get_total_patients()`, `Appointment.from_string()` |
| Static methods | `Person.is_valid_phone()`, `Appointment.is_valid_status()` |
| Data structures | `RecordManager` keeps dictionaries (id to object); lists for `Patient.records` and `Doctor.patients`; tuples for `Appointment.VALID_STATUSES` and `Patient.BLOOD_GROUPS` |
| Encapsulation | Private attributes (`__name`, `__phone`, `__national_id`, `__blood_group` and others) with getters and setters using `@property` |
| Inheritance | Single and hierarchical: `Person` to `Patient` and `Doctor`. Multiple: `Patient(Person, Auditable)` and `Doctor(Person, Auditable)`. Method overriding and `super()` in the constructors. The GUI tabs inherit from `CrudTab` |
| Polymorphism and abstraction | Abstract base class `Person` with the abstract method `get_summary()`, overridden by `Patient` and `Doctor` |
| PostgreSQL | `database/db.py` (psycopg2) and `database/schema.sql` |
| GUI | `gui/` (PyQt6): connection dialog, main window with four tabs, styles |

## Project structure

```
main.py                  start the application
demo.py                  console demo (no database needed)
models/                  domain classes and RecordManager
database/db.py           PostgreSQL access (psycopg2)
database/schema.sql      database schema
gui/                     PyQt6 interface
requirements.txt         Python dependencies
```

## Setup
1. Install Python 3.10 or newer and PostgreSQL (pgAdmin is included in the installer).
2. In pgAdmin, create an empty database named `patient_records`.
3. Install the dependencies: `pip install -r requirements.txt`
4. Run the application: `python main.py`
5. In the connection window enter the host, port, database name, username and password,
   then click **Connect**. The tables are created from `database/schema.sql`.
6. To see the OOP concepts without a database, run `python demo.py`.

The password is typed in the connection window and is never stored in the code or in the repository.

## Example input and output

Input (Patients tab): name `Aminata Kamara`, phone `076123456`, date of birth `2001-05-14`,
national ID `SL123456`, blood group `O+`, then click **Add**.

Output in the table and in `python demo.py`:

```
Patient: Aminata Kamara | Blood group: O+ | ID: *****456
Dr. Sesay | General Medicine | Patients: 1
2026-11-20 | Aminata Kamara with Dr. Sesay | Scheduled
```

Invalid input is rejected with a message, for example `Phone must contain 7 to 20 digits (it may start with +)`.

## Alignment with Digital Public Goods (DPG) standards

| DPG indicator | How this project addresses it |
|---|---|
| Relevance to the SDGs | SDG 3, Good Health and Well-being: helps clinics keep organised patient records |
| Open licence | MIT licence (see `LICENSE`) |
| Clear ownership | Owned by the group members named above; the commit history shows contributions |
| Platform independence | Python, PyQt6 and PostgreSQL are open source and run on Windows, macOS and Linux |
| Documentation | This README, docstrings and comments, `schema.sql` and `demo.py` |
| Data extraction | Data is stored in a standard PostgreSQL database that can be exported with pgAdmin or `pg_dump` |
| Privacy and applicable laws | National IDs are masked in the interface; the database password is never stored in the code; only dummy data should be used for demonstrations |
| Standards and best practices | ISO dates (YYYY-MM-DD), parameterised SQL, foreign keys and CHECK constraints, input validation |
| Do no harm | Delete confirmation, validation before saving, and cascading deletes that stop orphaned records |

## Licence
MIT. See the `LICENSE` file.
