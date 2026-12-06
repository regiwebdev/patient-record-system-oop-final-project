from datetime import date, datetime


class Appointment:
    VALID_STATUSES = ("Scheduled", "Completed", "Cancelled")  # tuple (immutable)

    def __init__(self, patient, doctor, appointment_date, status="Scheduled", appointment_id=None):
        self.patient = patient                    # every value goes through a validating setter
        self.doctor = doctor
        self.appointment_date = appointment_date
        self.status = status
        self.appointment_id = appointment_id

    @staticmethod
    def is_valid_status(status):
        return status in Appointment.VALID_STATUSES

    @classmethod
    def from_string(cls, patient, doctor, date_string, status="Scheduled"):
        """Alternative constructor: build an Appointment from a text date."""
        return cls(patient, doctor, date_string, status)

    # ---------- encapsulated attributes ----------
    @property
    def patient(self):
        return self.__patient

    @patient.setter
    def patient(self, value):
        if value is None:
            raise ValueError("An appointment needs a patient")
        self.__patient = value

    @property
    def doctor(self):
        return self.__doctor

    @doctor.setter
    def doctor(self, value):
        if value is None:
            raise ValueError("An appointment needs a doctor")
        self.__doctor = value

    @property
    def appointment_date(self):
        return self.__appointment_date

    @appointment_date.setter
    def appointment_date(self, value):
        if isinstance(value, datetime):
            value = value.date()
        if isinstance(value, date):
            self.__appointment_date = value
            return
        try:
            self.__appointment_date = datetime.strptime(str(value), "%Y-%m-%d").date()
        except ValueError:
            raise ValueError("Appointment date must be in YYYY-MM-DD format")

    @property
    def status(self):
        return self.__status

    @status.setter
    def status(self, value):
        if not Appointment.is_valid_status(value):
            raise ValueError(f"Status must be one of {', '.join(Appointment.VALID_STATUSES)}")
        self.__status = value

    def complete(self):
        self.status = "Completed"

    def __str__(self):
        return (f"{self.appointment_date} | {self.patient.name} with "
                f"Dr. {self.doctor.name} | {self.status}")
