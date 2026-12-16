# pytest
# pytest DISCOVERS tests by file name (test_*.py or *_test.py) and nothing else
# in each test assert
# keep one logical check pest test function

# follows -> ARRANGE / ACT / ASSERT

# uv pip install pytest
# pytest -v


"""
a = 3
b = 4
if a == b:
    return True

assert a == b 
# if not matched then assertion error
"""
from appointment import Appointment, is_slot_available

def test_slot_is_available_when_no_existing_appointments():

    # ARRANGE
    existing : list[Appointment] = []
    candidate = Appointment(doctor="Dr. Amit", patient_name="Maya", start_hour=9)

    # ACT
    result = is_slot_available(existing, candidate)

    # ASSERT
    # if result is True:
    #     None

    assert result is True

def test_slot_is_unavailable_when_same_doctor_same_hour():
    existing = [Appointment(doctor="Dr. Alvarez", patient_name="A. Chen", start_hour=9)]
    candidate = Appointment(doctor="Dr. Alvarez", patient_name="J. Rivera", start_hour=9)

    result = is_slot_available(existing, candidate)

    assert result is False

def test_slot_is_available_when_different_doctor_same_hour():
    existing = [Appointment(doctor="Dr. Alvarez", patient_name="A. Chen", start_hour=9)]
    candidate = Appointment(doctor="Dr. Patel", patient_name="J. Rivera", start_hour=9)

    
    result = is_slot_available(existing, candidate)

    assert result is True



def test_slot_is_available_when_same_doctor_non_overlapping_hour():
    existing = [Appointment(doctor="Dr. Alvarez", patient_name="A. Chen", start_hour=9, duration_hours=1)]
    candidate = Appointment(doctor="Dr. Alvarez", patient_name="J. Rivera", start_hour=10)

    assert is_slot_available(existing, candidate) is True

def test_slot_is_unavailable_when_overlapping_a_longer_appointment():
    existing = [Appointment(doctor="Dr. Alvarez", patient_name="A. Chen", start_hour=9, duration_hours=2)]
    candidate = Appointment(doctor="Dr. Alvarez", patient_name="J. Rivera", start_hour=10)

    assert is_slot_available(existing, candidate) is False