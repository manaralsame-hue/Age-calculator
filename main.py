"""Age calculator: reads names with birth dates (dd-mm-yyyy)."""
import re
from datetime import date

DAYS = ("Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday")
DATE_PATTERN = re.compile(r"(\d{1,2})-(\d{1,2})-(\d{4})")


def parse_date(text, today):
    """Return a date object, or None if the text is not a valid birth date."""
    match = DATE_PATTERN.fullmatch(text.strip())
    if not match:  # symbols, negative values or wrong format
        return None
    day, month, year = map(int, match.groups())
    try:
        birth_date = date(year, month, day)  # rejects month 14, 30-2, ...
    except ValueError:
        return None
    return birth_date if birth_date <= today else None


def calculate_age(birth_date, today):
    """Full years between birth_date and today."""
    before_birthday = (today.month, today.day) < (birth_date.month, birth_date.day)
    return today.year - birth_date.year - before_birthday


def describe(person):
    return (f"{person['name']} is {person['age']} years old "
            f"and she/he was born on {person['day']}")


def process_people(*entries, today=None):
    """Accept any number of (name, date_text) tuples and print the report."""
    today = today or date.today()
    people = []

    for name, date_text in entries:
        name = name.strip().title()
        birth_date = parse_date(date_text, today)
        if birth_date is None:
            print(f"Invalid date: {name}")
            continue
        people.append({
            "name": name,
            "birth_date": birth_date,
            "age": calculate_age(birth_date, today),
            "day": DAYS[birth_date.weekday()],
        })

    for person in people:
        print(describe(person))

    # Oldest person = earliest birth date
    by_age = sorted(people, key=lambda p: p["birth_date"])

    if len(people) > 1:
        print(f"The oldest one is {by_age[0]['name']}")
        print(f"The youngest one is {by_age[-1]['name']}")
    else:
        print("There is no oldest or youngest person")

    print(f"Total People: {len(entries)}")

    print("\n--- Oldest to youngest ---")
    for person in by_age:
        print(describe(person))

    print("\n--- Inputs in reverse order ---")
    for name, date_text in entries[::-1]:
        print(f"{name}, {date_text}")

    print("\n--- Born on Sunday ---")
    sunday_names = [p["name"] for p in people if p["day"] == "Sunday"]
    print("\n".join(sunday_names) if sunday_names else "No one")


def read_entries():
    """Read 'name, dd-mm-yyyy' lines until an empty line."""
    print("Enter: name, dd-mm-yyyy  (press Enter on an empty line to finish)")
    entries = []
    while True:
        line = input("> ").strip()
        if not line:
            return entries
        name, comma, date_text = line.partition(",")
        if not comma or not name.strip():
            print("Wrong format. Example: Ali, 9-12-2009")
            continue
        entries.append((name.strip(), date_text.strip()))


if __name__ == "__main__":
    entries = read_entries()
    if entries:
        process_people(*entries)
    else:
        print("No people entered")
