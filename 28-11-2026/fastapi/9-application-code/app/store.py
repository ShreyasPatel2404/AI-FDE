WORK_ORDERS: dict[int, dict] = {
    1001: {
        "id": 1001,
        "machine_id": "CONV-07",
        "issue": "Belt slipping",
        "priority": "HIGH",
        "status": "OPEN",
        "internal_notes": "Supplier under contract dispute, do not mention to tech",
    },
    1002: {
        "id": 1002,
        "machine_id": "PUMP-12",
        "issue": "Seal leak",
        "priority": "MEDIUM",
        "status": "CLOSED",
        "internal_notes": "",
    },
}

_next_id = max(WORK_ORDERS) if WORK_ORDERS else 1000

def next_id() -> int:
    global _next_id
    _next_id += 1
    return _next_id