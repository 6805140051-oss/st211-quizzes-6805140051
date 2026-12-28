import random
import time


def get_temperature():
    return random.randint(-10, 40)


def describe_weather():
    t = get_temperature()
    if t < 0:
        return "Freezing"
    if t < 15:
        return "Cold"
    if t < 25:
        return "Pleasant"
    return "Hot"


class PaymentGateway:
    def charge(self, amount):
        raise NotImplementedError("Use a test gateway")


class OrderProcessor:
    def __init__(self, gateway):
        self.gateway = gateway

    def process(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be positive")
        return f"Order processed: {self.gateway.charge(amount)}"


def send_email(to, subject):
    raise NotImplementedError("No outbound email in this lab")


def notify_user(user_email):
    send_email(user_email, "Welcome!")
    return f"Notified {user_email}"


def charge_with_retry(gateway, amount, max_attempts=3):
    for attempt in range(max_attempts):
        try:
            return gateway.charge(amount)
        except ConnectionError:
            if attempt == max_attempts - 1:
                raise


def get_timestamp():
    return int(time.time())
