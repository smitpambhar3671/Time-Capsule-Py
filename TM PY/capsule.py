"""capsule.py - the Capsule class and file storage for Version 2."""
import json
from datetime import date, datetime

DATE_FORMAT = "%d-%m-%Y"
DATA_FILE = "capsules.json"


def today():
    return date.today()


def parse_date(text):
    """Convert 'DD-MM-YYYY' to a date. Raises ValueError for anything else."""
    return datetime.strptime(text.strip(), DATE_FORMAT).date()


def show_date(d):
    return d.strftime(DATE_FORMAT)


class Capsule:
    """A message that stays locked until its unlock date."""

    def __init__(self, title, message, unlock_date):
        self.title = title
        self.message = message
        self.unlock_date = unlock_date

    def is_ready(self):
        return today() >= self.unlock_date

    def days_left(self):
        return max((self.unlock_date - today()).days, 0)

    def to_dict(self):
        return {"title": self.title, "message": self.message,
                "unlock_date": show_date(self.unlock_date)}

    @classmethod
    def from_dict(cls, record):
        return cls(record["title"], record["message"], parse_date(record["unlock_date"]))


def load_all():
    """Return a list of Capsule objects. Missing/unreadable file gives an empty list."""
    try:
        with open(DATA_FILE, encoding="utf-8") as handle:
            records = json.load(handle)
    except FileNotFoundError:
        print("No capsule file yet - a new one will be created.")
        return []
    except (ValueError, OSError):
        print("The capsule file is damaged - starting with an empty list.")
        return []
    capsules, skipped = [], 0
    for record in records:
        try:
            capsules.append(Capsule.from_dict(record))
        except (KeyError, ValueError, TypeError):
            skipped += 1
    print(f"{len(capsules)} capsule(s) loaded." + (f" {skipped} damaged entry skipped." if skipped else ""))
    return capsules


def save_all(capsules):
    try:
        with open(DATA_FILE, "w", encoding="utf-8") as handle:
            json.dump([c.to_dict() for c in capsules], handle, indent=2)
    except OSError as err:
        print("Could not save:", err)
