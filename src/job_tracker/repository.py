from datetime import date
from job_tracker.models import Application, Status

class InvalidApplicationIdError(Exception):
    "raised when trying to get an application with an invalid application ID"

class InvalidStatusError(Exception):
    "this is an invalid status"


class InMemoryRepository:
    def __init__(self) -> None:
        self._applications: dict[int, Application] = {}
        self._next_id = 1

    def add(self, app: Application) -> int:
        app_id = self._next_id
        self._applications[app_id] = app
        self._next_id += 1
        return app_id
    

    def list_all(self) -> list[Application]:
        return sorted(self._applications.values(), key=lambda app: app.applied_on)


    def get(self, appId: int) -> Application:
        app =  self._applications[appId]
        if app is None:
            raise InvalidApplicationIdError
        else:
             return app


    def listByStatus(self, status):
        applications = []
        for application in self._applications.values():
            if application.status == status:
                applications.append(application)

        return sorted(applications, key = lambda app: app.applied_on)


    def followUpsDue(self, due_date: date) -> list[Application]:
        applications = []
        for app in self._applications.values():
            if app.follow_up_on is not None and app.follow_up_on <= due_date:
                applications.append(app)


        return sorted(applications, key = lambda app: app.follow_up_on or date.min)




    



