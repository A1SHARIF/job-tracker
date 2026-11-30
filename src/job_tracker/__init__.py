import logging
from datetime import date

from job_tracker.models import Application, Status
from job_tracker.repository import InMemoryRepository


def main() -> None:
    logging.basicConfig(
        filename="tracker.log",
        level=logging.INFO,
        format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    )

    repo = InMemoryRepository()
    repo.add(
        Application(
            company="Wise",
            role="Grad SWE",
            applied_on=date(2026, 11, 14),
            status=Status.APPLIED,
        )
    )
    print(repo.list_all())