import logging
from datetime import date

from job_tracker.models import Application, Status

logger = logging.getLogger(__name__)


class InvalidApplicationIdError(Exception):
    """Raised when no application has the given id."""


class InMemoryRepository:
    def __init__(self) -> None:
        self._applications: dict[int, Application] = {}
        self._next_id = 1

    def add(self, app: Application) -> int:
        app_id = self._next_id
        self._applications[app_id] = app
        self._next_id += 1
        logger.info("Added application %s for %s", app_id, app.company)
        return app_id

    def get(self, app_id: int) -> Application:
        app = self._applications.get(app_id)
        if app is None:
            raise InvalidApplicationIdError(f"No application with id {app_id}")
        return app

    def list_all(self) -> list[Application]:
        return sorted(self._applications.values(), key=lambda app: app.applied_on)

    def list_by_status(self, status: Status) -> list[Application]:
        return [app for app in self.list_all() if app.status == status]

    def follow_ups_due(self, today: date) -> list[Application]:
        due = [
            app
            for app in self._applications.values()
            if app.follow_up_on is not None and app.follow_up_on <= today
        ]
        return sorted(due, key=lambda app: app.follow_up_on or date.min)
