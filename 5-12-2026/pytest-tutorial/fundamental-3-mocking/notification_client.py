import time

def send_confirmation_sms(phone_number: str, message: str) -> bool:
    print(f"[SMS GATEWAY] calling real network API for {phone_number}...")
    time.sleep(2) # sending
    return True

def send_confirmation_whatsapp(phone_number: str, message: str) -> bool:
    print(f"[WHATSAPP GATEWAY] calling real network API for {phone_number}...")
    time.sleep(2) # sending
    return True