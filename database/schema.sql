-- PostgreSQL schema for the Patient Record System
CREATE TABLE IF NOT EXISTS patients (
    id            SERIAL PRIMARY KEY,
    name          VARCHAR(100) NOT NULL,
    phone         VARCHAR(20),
    date_of_birth DATE NOT NULL,
    national_id   VARCHAR(30) UNIQUE NOT NULL,
    blood_group   VARCHAR(5)
);

CREATE TABLE IF NOT EXISTS doctors (
    id             SERIAL PRIMARY KEY,
    name           VARCHAR(100) NOT NULL,
    phone          VARCHAR(20),
    date_of_birth  DATE NOT NULL,
    specialization VARCHAR(100),
    license_no     VARCHAR(30) UNIQUE NOT NULL
);

CREATE TABLE IF NOT EXISTS appointments (
    id               SERIAL PRIMARY KEY,
    patient_id       INTEGER NOT NULL REFERENCES patients(id) ON DELETE CASCADE,
    doctor_id        INTEGER NOT NULL REFERENCES doctors(id) ON DELETE CASCADE,
    appointment_date DATE NOT NULL,
    status           VARCHAR(20) NOT NULL DEFAULT 'Scheduled'
        CHECK (status IN ('Scheduled', 'Completed', 'Cancelled'))
);

CREATE TABLE IF NOT EXISTS medical_records (
    id           SERIAL PRIMARY KEY,
    patient_id   INTEGER NOT NULL REFERENCES patients(id) ON DELETE CASCADE,
    diagnosis    TEXT NOT NULL,
    treatment    TEXT NOT NULL,
    date_created DATE NOT NULL DEFAULT CURRENT_DATE
);
