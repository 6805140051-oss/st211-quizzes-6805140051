from unittest.mock import Mock, patch, call
import pytest
import lab06_services as services


@pytest.mark.parametrize(
    "temp,label",
    [
        (-1, "Freezing"),
        (0, "Cold"),
        (14, "Cold"),
        (15, "Pleasant"),
        (24, "Pleasant"),
        (25, "Hot"),
    ],
)
def test_weather_boundaries(temp, label):
    with patch.object(services, "get_temperature", return_value=temp):
        assert services.describe_weather() == label


def test_payment():
    gateway = Mock(spec=services.PaymentGateway)
    gateway.charge.return_value = "OK"
    assert services.OrderProcessor(gateway).process(120) == "Order processed: OK"
    gateway.charge.assert_called_once_with(120)


@pytest.mark.parametrize("amount", [0, -1])
def test_invalid_amount_is_not_charged(amount):
    gateway = Mock()
    with pytest.raises(ValueError, match="positive"):
        services.OrderProcessor(gateway).process(amount)
    gateway.charge.assert_not_called()


@patch("lab06_services.send_email")
def test_notification(send):
    address = "sample@example.org"
    assert services.notify_user(address) == f"Notified {address}"
    send.assert_called_once_with(address, "Welcome!")


def test_gateway_method():
    with patch.object(services.PaymentGateway, "charge", return_value="PAID") as charge:
        processor = services.OrderProcessor(services.PaymentGateway())
        assert processor.process(45) == "Order processed: PAID"
        charge.assert_called_once_with(45)


def test_retry_success():
    gateway = Mock()
    gateway.charge.side_effect = [ConnectionError(), ConnectionError(), "SUCCESS"]
    assert services.charge_with_retry(gateway, 100) == "SUCCESS"
    assert gateway.charge.call_args_list == [call(100)] * 3


def test_retry_limit():
    gateway = Mock()
    gateway.charge.side_effect = ConnectionError("offline")
    with pytest.raises(ConnectionError, match="offline"):
        services.charge_with_retry(gateway, 50, 2)
    assert gateway.charge.call_count == 2


def test_clock():
    with patch("lab06_services.time.time", return_value=1234.5):
        assert services.get_timestamp() == 1234


def test_dynamic_response():
    gateway = Mock()
    gateway.charge.side_effect = lambda amount: "OK" if amount <= 500 else "DECLINED"
    processor = services.OrderProcessor(gateway)
    assert processor.process(500) == "Order processed: OK"
    assert processor.process(501) == "Order processed: DECLINED"
