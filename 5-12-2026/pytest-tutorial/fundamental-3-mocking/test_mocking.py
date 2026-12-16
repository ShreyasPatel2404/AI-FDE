import time
import pytest
import scheduling
import notification_client
from appointment import Appointment
from scheduling import SlotConflictError, book_appointment

from unittest.mock import Mock

# TECHNIQUE-1
# No mocking library at all

def test_booking_succeeds_without_calling_the_real_sms_gateway():
    calls = []

    def fake_notifier(phone, message):
        calls.append((phone, message))
        return True

    existing: list[Appointment] = []
    candidate = Appointment(doctor="Dr. Alvarez", patient_name="A. Chen", start_hour=9)

    start = time.perf_counter()
    result = book_appointment(existing, candidate, "+15550100", notifier=fake_notifier)
    elapsed = time.perf_counter() - start

    assert result is candidate
    assert elapsed < 0.1
    assert calls == [("+15550100", "Your appointment with Dr. Alvarez is confirmed.")]

# TECHNIQUE 2 - unittest.mock.Mock: a ready-made fake with built-in call
def test_mock_object_records_exactly_how_it_was_called():
    mock_notifier = Mock(return_value=True)

    existing: list[Appointment] = []
    candidate = Appointment(doctor="Dr. Patel", patient_name="B. Osei", start_hour=10)

    book_appointment(existing, candidate, "+15550101", notifier=mock_notifier)

    mock_notifier.assert_called_once_with(
        "+15550101", "Your appointment with Dr. Patel is confirmed."
    )

    assert mock_notifier.call_count == 1
    # did we call this mock function 1 time
    # did we pass the exact parameter mentioned

def test_conflicting_booking_never_calls_the_notifier_at_all():
    mock_notifier = Mock()
    existing = [Appointment(doctor="Dr. Alvarez", patient_name="A. Chen", start_hour=9)]
    candidate = Appointment(doctor="Dr. Alvarez", patient_name="New Patient", start_hour=9)

    with pytest.raises(SlotConflictError):
        book_appointment(existing, candidate, "+15550102", notifier=mock_notifier)

    mock_notifier.assert_not_called()

# TECHNIQUE - 3
# MONKEYPATCH

def test_monkeypatch_replaces_the_module_level_dependency(monkeypatch):

    received = {}

    def fake_notifier(phone, message):
        received["phone"] = phone
        received["message"] = message
        return True

    monkeypatch.setattr(notification_client, "send_confirmation_sms", fake_notifier)

    appointment = Appointment(doctor="Dr. Nguyen", patient_name="C. Diaz", start_hour=14)

    start = time.perf_counter()
    scheduling.send_appointment_reminder(appointment, "+15550103")
    elapsed = time.perf_counter() - start

    assert elapsed < 0.1, "the real 2-second gateway must not have run"
    assert received == {
        "phone": "+15550103",
        "message": "Reminder: you have an appointment with Dr. Nguyen tomorrow.",
    }