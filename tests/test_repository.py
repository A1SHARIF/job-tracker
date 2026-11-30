from datetime import date

import pytest

from job_tracker.models import Application, Status

from job_tracker.repository import InMemoryRepository, InvalidStatusError, InvalidApplicationIdError


def make_application(status: Status = Status.APPLIED) -> Application:
    return Application(
        company="Wise",
        role="Grad SWE",
        applied_on=date(2026, 11, 14),
        status=status,
    )

def test_add_appliction() -> None:
    app = make_application()
    repo = InMemoryRepository()

    app_id = repo.add(app)
    assert repo._applications.get(app_id) == app


 