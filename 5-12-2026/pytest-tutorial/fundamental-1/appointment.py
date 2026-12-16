from dataclasses import dataclass

a : int = 1 # type hint -> decoration/code-editor # python

@dataclass
class Appointment:
    doctor : str
    patient_name : str
    start_hour : int # 0-23
    duration_hours : int = 1

# 12
def slots_overlap(a: Appointment, b: Appointment):
    a_end = a.start_hour + a.duration_hours
    b_end = b.start_hour + b.duration_hours
    # a.start_hour < b_end <---- the existing appoinment start time is smaller than candidate time request
    return a.start_hour < b_end and b.start_hour < a_end

# user send -> request => x time with y doctor
def is_slot_available(existing : list[Appointment], candidate : Appointment) -> bool:
    for appointment in existing:
        if appointment.doctor != candidate.doctor:
            continue
        if slots_overlap(appointment, candidate):
            return False
    return True