from datetime import date

import pytest

from job_tracker.models import Application, InvalidTransitionError, Status


def make_application(status: Status = Status.APPLIED) -> Application:
    return Application(
        company="Wise",
        role="Grad SWE",
        applied_on=date(2026, 11, 14),
        status=status,
    )


def test_applied_can_move_to_interviewing() -> None:
    app = make_application()
    app.advance_to(Status.INTERVIEWING)
    assert app.status == Status.INTERVIEWING


def test_applied_cannot_jump_to_offer() -> None:
    app = make_application()
    with pytest.raises(InvalidTransitionError):
        app.advance_to(Status.OFFER)
