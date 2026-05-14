import os
import requests

FAST2SMS_API_URL = "https://www.fast2sms.com/dev/bulkV2"

def send_sms(api_key, numbers, message, sender_id=None, route="dlt", language="english"):
    if not api_key:
        raise ValueError("FAST2SMS API key is missing.")
    if not numbers:
        raise ValueError("No phone numbers provided.")
    if not message:
        raise ValueError("Message cannot be empty.")

    payload = {
        "route": route,
        "message": message,
        "language": language,
        "numbers": ",".join(numbers),
    }
    if sender_id:
        payload["sender_id"] = sender_id

    headers = {
        "authorization": api_key,
        "Content-Type": "application/x-www-form-urlencoded",
        "Cache-Control": "no-cache",
    }

    response = requests.post(FAST2SMS_API_URL, data=payload, headers=headers, timeout=20)
    response.raise_for_status()
    return response.json()

def send_sms_from_env(numbers, message):
    api_key = os.getenv("FAST2SMS_API_KEY")
    sender_id = os.getenv("FAST2SMS_SENDER_ID")
    route = os.getenv("FAST2SMS_ROUTE", "dlt")
    language = os.getenv("FAST2SMS_LANGUAGE", "english")
    return send_sms(api_key, numbers, message, sender_id=sender_id, route=route, language=language)
