from dataclasses import dataclass
from datetime import date
from enum import Enum

class InvalidTransitionError(Exception):
    "raised when an application tries to do an invalid transition"


class Status(Enum):
    APPLIED = "applied"
    INTERVIEWING = "interviewing"
    ASSESSMENT = "assessment"
    OFFER = "offer"
    REJECTED = "rejected"
    WITHDRAWN = "withdrawn"

allowed_Transitions: dict[Status, set[Status]]= {Status.APPLIED: {Status.ASSESSMENT, Status.INTERVIEWING, Status.REJECTED, Status.WITHDRAWN},
                                                 Status.ASSESSMENT: {Status.INTERVIEWING, Status.REJECTED, Status.WITHDRAWN},
                                                 Status.INTERVIEWING: {Status.OFFER, Status.REJECTED, Status.WITHDRAWN},
                                                 Status.OFFER: set(),
                                                 Status.REJECTED: set(),
                                                 Status.WITHDRAWN: set()
                                                 }

@dataclass
class Application:
    company: str
    role: str
    applied_on: date
    status: Status = Status.APPLIED
    follow_up_on: date | None = None
    notes: str = ""

    def advance_to(self, new_status: Status):
        if new_status in allowed_Transitions[self.status]:
            self.status = new_status
        else:
            raise InvalidTransitionError(f"Cannot change {self.status} to {new_status}")
    




