import notification_client
from appointment import Appointment, is_slot_available
from notification_client import send_confirmation_sms

class SlotConflictError(Exception):
    pass


def book_appointment(
    existing: list[Appointment],
    candidate: Appointment,
    patient_phone: str,
    # notifier="SMS / WHATSAPP / MAIL"
    # notifier = notification_client.send_confirmation_sms
    notifier = send_confirmation_sms) -> Appointment:

    if not is_slot_available(existing, candidate):
        raise SlotConflictError(
            f"{candidate.doctor} is already booked at {candidate.start_hour}:00"
        )

    existing.append(candidate)
    notifier(
        patient_phone,
        f"Your appointment with {candidate.doctor} is confirmed."
    )
    return candidate


def send_appointment_reminder(appointment: Appointment, patient_phone: str) -> None:
    # VIA SMS
    notification_client.send_confirmation_sms(
        patient_phone,
        f"Reminder: you have an appointment with {appointment.doctor} tomorrow."
    )