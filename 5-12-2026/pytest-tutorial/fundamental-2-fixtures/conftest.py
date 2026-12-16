# pytest automatically discovers fixtures defined here(conftest.py)
import pytest
from appointment import Appointment

@pytest.fixture
def busy_clinic_day() -> list[Appointment]:

    # DB connection
    # cursor.execute(SQL QUERY)
    # return cursor.fetchall()
    return [
        Appointment(doctor="Dr. Alvarez", patient_name="A. Chen", start_hour=9),
        Appointment(doctor="Dr. Alvarez", patient_name="B. Osei", start_hour=11),
        Appointment(doctor="Dr. Patel", patient_name="C. Diaz", start_hour=9, duration_hours=2),
    ]