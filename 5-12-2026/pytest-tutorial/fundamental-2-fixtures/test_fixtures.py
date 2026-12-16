import pytest
from appointment import Appointment, is_slot_available

# db connection

def test_new_slot_conflicts_with_busy_doctor(busy_clinic_day):

    # ARRANGE
    candidate = Appointment(doctor="Dr. Alvarez", patient_name="Shambo", start_hour=9)

    # ACT and ASSERT
    assert is_slot_available(busy_clinic_day, candidate) is False
    # assert is_slot_available(db, candidate) is False


def test_new_slot_is_free_for_an_uninvolved_doctor(busy_clinic_day):
    candidate = Appointment(doctor="Dr. Nguyen", patient_name="Shambo", start_hour=9)

    assert is_slot_available(busy_clinic_day, candidate) is True


@pytest.fixture
def tracked_appointment_count():
    appointments: list[Appointment] = []
    print("\n[setup] starting with an empty appointment list")
    yield appointments
    print(f"\n[teardown] test finished with {len(appointments)} appointment(s) recorded")

    # cleanup
    # 1 at a time
    # when tracked_appointment_count is completed

def test_yield_fixture_setup_and_teardown_both_run(tracked_appointment_count):
    tracked_appointment_count.append(
        Appointment(doctor="Dr. Alvarez", patient_name="A. Chen", start_hour=9)
    )
    assert len(tracked_appointment_count) == 1

# pytest hides the print() output
# pytest -v -s
# -s disables pytest's output capturing