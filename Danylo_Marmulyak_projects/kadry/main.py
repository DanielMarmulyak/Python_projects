from dataclasses import dataclass, field, replace
from typing import Any, Optional, List
from enum import Enum, auto
from abc import ABC, abstractmethod
import logging

class DataError(Exception):
    pass

@dataclass(frozen=True)
class Employee:
    id: str
    age: int
    contract:str
    salary: int

class EmployeeFactory:
    def create(self, data: dict[str, Any]) -> Employee:
        required = ["id", "age", "contract", "salary"]
        for k in required:
            if k not in data:
                raise DataError(f"Missing key: {k}")
        return Employee(id=str(data["id"]),
                        age=int(data["age"]),
                        salary=int(data["salary"]),
                        contract=str(data["contract"]))

class State(Enum):
    ELIGIBLE = auto()
    NOT_ELIGIBLE = auto()
    MANUAL_CHECK = auto()

@dataclass(frozen=True)
class EvaluationResult:
    status: State
    reasons: list[str] = field(default_factory=list)
    def add_reason(self, reason: str) -> "EvaluationResult":
        return replace(self, reasons=self.reasons + [reason])

class ValidationStrategy(ABC):
    @abstractmethod
    def check(self, employee: Employee) -> Optional[EvaluationResult]:
        ...

class SeniorityRule(ValidationStrategy):
    def check(self, employee: Employee) -> Optional[EvaluationResult]:
        logging.info("Checking SeniorityRule for %s", employee.id)
        if employee.age > 60:
            return EvaluationResult(status=State.MANUAL_CHECK).add_reason("age > 60")
        return None
class ContractTypeRule(ValidationStrategy):
    def check(self, employee: Employee) -> Optional[EvaluationResult]:
        logging.info("Checking ContractTypeRule for %s", employee.id)
        if employee.contract == "B2B":
            return EvaluationResult(status=State.ELIGIBLE).add_reason("contract == B2B")
        return None

class HighSalaryRule(ValidationStrategy):
    def check(self, employee: Employee) -> Optional[EvaluationResult]:
        logging.info("Checking HighSalaryRule for %s", employee.id)

        if employee.salary > 10000:
            return EvaluationResult(status=State.ELIGIBLE).add_reason("salary > 10000")
        return None

class DefaultRule(ValidationStrategy):
    def check(self, employee: Employee) -> Optional[EvaluationResult]:
        logging.info("Checking DefaultRule for %s", employee.id)
        return EvaluationResult(status=State.NOT_ELIGIBLE).add_reason("NO rules matched")



class RuleEngine:
    def __init__(self, rules: list[ValidationStrategy]):
        self.rules = rules
    def add_rule(self, rule: ValidationStrategy):
        self.rules.append(rule)
    def run(self, employee: Employee) -> EvaluationResult:
        for r in self.rules:
            result = r.check(employee)
            if result is not None:
                return result




if __name__ == "__main__":
    logging.basicConfig(
        level=logging.INFO,
        format="%(levelname)s:%(name)s:%(message)s"
    )
    raw_employees = [{"id": "E-01", "age": 25, "contract": "B2B", "salary": 12000},
                     {"id": "E-02", "age": 17, "contract": "EMP", "salary": 3000},
                     # niepełnolet.
                     {"id": "E-03", "age": 45, "contract": "EMP", "salary": -5000},
                     # pensja
                     {"id": "E-04", "age": 67, "contract": "EMP", "salary": 8000},
                     {"id": "E-05", "age": 30, "contract": "B2B", "salary": 4000}]

    valid_employees = [employee for employee in raw_employees if employee["age"] >= 18
                       and employee["salary"] >= 0]
    engine = RuleEngine([])
    engine.add_rule(SeniorityRule())
    engine.add_rule(ContractTypeRule())
    engine.add_rule(HighSalaryRule())
    engine.add_rule(DefaultRule())

    factory = EmployeeFactory()

    for em in valid_employees:
        try:
            e = factory.create(em)
        except DataError as err:
            logging.error("[ERROR] Invalid record: %s | %s", em, err)
            continue
        except ValueError as err:
            logging.error("[ERROR] Bad value in record: %s | %s", em, err)
            continue
        result = engine.run(e)
        logging.info("[RESULT] ID: %s | Status: %s | Reasons: %s", e.id, result.status.name, result.reasons)









