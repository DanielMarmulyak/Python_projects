import logging
from dataclasses import dataclass, asdict
from functools import wraps
from typing import Iterator
from abc import ABC, abstractmethod
import json

class InvalidValueError(Exception):
    pass

@dataclass(frozen=True)
class OrderChange:
    id: str
    status: str
    value: float

def retry(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        for attempt in range(1, 4):
            try:
                return func(*args, **kwargs)
            except InvalidValueError:
                raise
            except Exception as e:
                logging.warning("Attempt %d/3 failed: %s", attempt, type(e).__name__)
                if attempt == 3:
                    raise
    return wrapper

def order_change_stream(orders: list[dict[str,str|float]]) -> Iterator[OrderChange]:
    last_status_id = {}
    for order in orders:
        try:
            order_id = order["id"]
            status = order["status"]
            value = order["value"]
            if value < 0:
                raise InvalidValueError("Negative value")
            prev = last_status_id.get(order_id)
            if prev != status:
                last_status_id[order_id] = status
                yield OrderChange(order_id, status, float(value))
            else:
                logging.info("Duplicate status skipped for %s: %s", order_id, status)
        except InvalidValueError as e:
            logging.error("Business error for %s: %s", order.get("id", "?"), e)
            continue
        except Exception as e:
            logging.error("Unexpected error for record %s: %s", order, e)
            continue

class Observer(ABC):
    @abstractmethod
    def update(self, event: OrderChange) -> None:
        pass

class Subject:
    def __init__(self):
        self._observers = []
    def attach(self, observer: Observer) -> None:
        self._observers.append(observer)
    def notify(self, event: OrderChange) -> None:
        for obs in self._observers:
            obs.update(event)

class EmailObserver(Observer):
    def __init__(self):
        self._failed_once = False
    @retry
    def update(self, event: OrderChange) -> None:
        if event.status == "PAID" and not self._failed_once:
            self._failed_once = True
            raise ConnectionError("Mail service unavailable")
        print("Sending email...")

class AuditObserver(Observer):
    def __init__(self):
        self.events: list[OrderChange] = []
    @retry
    def update(self, event: OrderChange) -> None:
        self.events.append(event)

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    raw_orders = [{"id": "ORD-1", "status": "NEW", "value": "100.00"},
                  {"id": "ORD-2", "status": "PAID", "value": 50.0},  # Różne typy
                  {"id": "ORD-1", "status": "SHIPPED", "value": 100}, # Zmiana stanu
                  {"id": "ORD-3", "status": "ERROR", "value": -10}, # Błąd walidacji
                  {"id": "ORD-1", "status": "SHIPPED", "value": 100}, # Duplikat
                  {"id": "ORD-2", "status": "DELIVERED", "value": 50} ]

    logging.info("Raw orders count: %d", len(raw_orders))
    clean_orders = [{"id": order.get("id", ""),
                     "status": order.get("status", ""),
                     "value": float(order.get("value", 0))}
                     for order in raw_orders]
    logging.info("Clean orders count: %d", len(clean_orders))

    subject = Subject()
    email = EmailObserver()
    audit = AuditObserver()

    subject.attach(email)
    subject.attach(audit)

    for event in order_change_stream(clean_orders):
        subject.notify(event)

    report_data = [asdict(e) for e in audit.events]
    try:
        with open("report.json", "w", encoding="utf-8") as f:
            json.dump(report_data, f, indent=2)
        logging.info("Saved report.json with %d events", len(report_data))
    except (OSError, PermissionError) as e:
        logging.error("Failed to save JSON report: %s", e)



